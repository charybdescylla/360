# Upscale local (CIFOR host) — SeedVR2 3B ×N et RealESRGAN ×4

Deux moteurs, même contrat orchestrateur : `media.agrandir(asset_id, source=..., moteur="seedvr2"|"esrgan", facteur=4, seed=0)` → PNG dans `pupitre/documents/media/<asset_id>.png`, ligne de manifeste, `declarer()` automatique (`statut: declare` à valider au pupitre).

## Poids et chemins
| moteur | fichiers | taille | source |
|---|---|---|---|
| seedvr2 | `models/diffusion_models/seedvr2_3b_int8_convrot.safetensors` | 3,2 Go | `Comfy-Org/SeedVR2` (non gaté) |
| seedvr2 | `models/vae/seedvr2_ema_vae_fp16.safetensors` | 480 Mo | `Comfy-Org/SeedVR2` |
| esrgan | `models/upscale_models/RealESRGAN_x4plus.safetensors` | 66 Mo | `Comfy-Org/Real-ESRGAN_repackaged` |

Tous sous `/mnt/data/comfyui/models/` (mapping `extra_model_paths.yaml`). Le dossier `upscale_models/` n'existait pas : le créer avant de télécharger. ComfyUI rafraîchit ses listes de modèles sur le mtime du dossier — pas de redémarrage nécessaire (`/object_info/UpscaleModelLoader` affiche le fichier dans la seconde).

## Graphe SeedVR2 (`~/comfyui/cifor_workflows/seedvr2_upscale.json`, format API)

Topologie extraite du template officiel `utility_seedvr2_3b_int8_upscale_image.json` — attention, celui-ci cache le pipeline dans un **subgraph** (`definitions.subgraphs[0].nodes`) ; il faut le déplier pour lire les nœuds réels.

```
UNETLoader(seedvr2_3b_int8_convrot.safetensors, weight_dtype=default) ─┬─ MODEL
VAELoader(seedvr2_ema_vae_fp16.safetensors) ─────────────────────────── VAE
LoadImage ─ IMAGE
  → ResizeImageMaskNode(input=IMAGE, resize_type="scale by multiplier", resize_type.multiplier=4.0, scale_method="lanczos")
  → SeedVR2Preprocess(resized_images)                     # patchify / normalisation attendue par SeedVR2
  → VAEEncode(pixels, vae)                                # LATENT de conditionnement
  → SeedVR2Conditioning(model, vae_conditioning=ce LATENT) # → positive, negative (les deux utiles)
KSampler(model, positive, negative, latent_image=VAEEncode.LATENT, seed, steps=1, cfg=1.0, sampler_name="euler", scheduler="simple", denoise=1.0)
  → VAEDecode(samples, vae)
  → SeedVR2PostProcessing(images=decode, original_resized_images=resize, color_correction_method="lab")
  → SaveImage
```

Pièges de validation API (HTTP 400, détail dans `node_errors`, souvent caché par `run.py`) :
- `KSampler` exige **`steps` et `cfg`** en plus des champs habituels (`required_input_missing: steps, cfg`). Mettre `steps=1, cfg=1.0` : c'est un sampler 1 pas, pas un échantillonneur classique.
- `ResizeImageMaskNode` : combo dynamique + sous-entrée à plat → `"resize_type": "scale by multiplier"`, `"resize_type.multiplier": 4.0`, `"scale_method": "lanczos"` (le template UI montre 3 widgets, l'API attend ces clés séparées). Pour un ×N libre, c'est `resize_type.multiplier` qu'on surcharge.
- `SeedVR2PostProcessing.color_correction_method` : `lab` (le plus fidèle, retenu), `wavelet`, `adain`, `none` (valeur du template).
- Le template UI câble `LoadImage.mask → JoinImageWithAlpha → Resize` pour préserver un alpha : inutile pour des PNG RGB sans transparence, brancher l'IMAGE du `LoadImage` directement au resize.
- `seed` (KSampler) change la variante : à seed égal les pixels sont identiques d'un run à l'autre (vérifié sur 4608×3072).

## Mesures (Turing, bf16, 1152×768 → 4608×3072)
- SeedVR2 : **~443 s** (7,4 min), VRAM ~7 Go au démarrage → ~17 Go en pic, 100 % de charge. **Tout ComfyUI tourne sur GPU1** (`comfyui.service` : `CUDA_VISIBLE_DEVICES=1`) : le run SeedVR2 y **décharge les poids Ideogram** (~45 → ~7–17 Go), Ideogram se recharge au render suivant. **GPU0 porte qwen4/llama.cpp (8080) + l'embedding (8081)** — ne jamais dire « Ideogram sur GPU0 ». Vérifier : `nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv`, `systemctl cat comfyui | grep CUDA_VISIBLE_DEVICES`. Lancer en `terminal(background=True, notify=True)` — dépasse le plafond d'un appel foreground (~420 s).
- RealESRGAN : **10–14 s**, même GPU1 (même process ComfyUI), déterministe. Le PNG diffère par ses métadonnées (sha256 ≠) mais les pixels sont identiques entre deux rendus.
- Comparatif qualitatif (mêmes crops) : SeedVR2 = contours et texture de peau/hair restitués, contraste légèrement plus fort ; RealESRGAN = lisse « plastique » sur les visages, très bon sur les textures (pagne, bois, mains) ; Lanczos = flou. Le petit texte des feuilles reste inventé dans les deux (SeedVR2 non testé sur du texte réel — ne pas le promettre). **Limite dure (verdict utilisateur 16/12)** : sur un visage **déformé ou inventé** par la génération (visage de fond de photo de groupe, ou mauvaise identité), SeedVR2 le rend **plus net donc pire** — l'upscale n'améliore que ce qui existait déjà. Corriger la scène à la source (2 Mpx, cadrage, moins de visages) avant d'upscaler ; ne pas proposer SeedVR2 comme remède aux « problèmes de visages ».
- Contrainte de sortie : `_verifier_taille` · surface ≤ 4096×4096 = 16,78 Mpx → 4× passe jusqu'à ~1,05 Mpx de source (1152×768 = 0,88 Mpx OK ; 1024×1024 = 1,048 Mpx OK). Au-delà, baisser `facteur` pour seedvr2.
