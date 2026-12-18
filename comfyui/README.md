# Kit ComfyUI distant (port 8189) — Ideogram 4.6 / SeedVR2 / ESRGAN / LTX-2.5

Accès à distance au ComfyUI de la machine **DeepLearning1** (`172.22.243.92`, GPU1),
exposé par le tunnel SSH/PuTTY déjà utilisé pour Hermes.

## Convention de ports (à ne pas confondre)

| Port sur le poste | Ce que c'est |
|---|---|
| `8188` | ComfyUI **local** du poste (autre serveur, autres modèles) |
| `8189` | tunnel → ComfyUI **distant** (DeepLearning1, GPU1) — cible de ce kit |

Tunnel (même session PuTTY que Hermes, ou en ligne de commande) :

- PuTTY : Connection → SSH → Tunnels — Source `8189`, Destination `127.0.0.1:8188`, Local, Add.
  (Pour un agent dans WSL : cocher « Local ports accept connections from other hosts » et viser
  l'IP Windows vue de WSL, ou plus simple lancer depuis WSL :
  `ssh -N -L 8189:127.0.0.1:8188 xanicola@172.22.243.92`.)
- `/etc/hosts` ou alias : rien à ajouter, tout passe par `http://127.0.0.1:8189`.

Le serveur écoute `127.0.0.1:8188` côté DeepLearning1, **sans authentification** : ne jamais le
relier au LAN, uniquement via le tunnel.

## Vérifier / utiliser

```bash
cd comfyui
python3 comfy_client.py --check        # doit montrer : ComfyUI 0.48.0, torch 2.14.1+cu130,
                                       # argv ... --port 8188, Quadro RTX 8000, 47 GiB
```

Identité attendue de la réponse `--check` si le tunnel pointe sur le bon serveur :
comfyui `0.48.0`, python/torch `3.12.3 / 2.14.1+cu130`,
argv `main.py --listen 127.0.0.1 --port 8188 --disable-auto-launch`,
GPU `cuda:0 Quadro RTX 8000` (~47 GiB libres). Si tu vois autre chose → tu parles au ComfyUI local (8188).

Soumettre un graphe (client stdlib, aucune dépendance) :

```bash
# texte → image (magic prompt Qwen3-VL, ~2,5 min à 768²/1024²)
python3 comfy_client.py workflows/ideogram46_t2i.json \
    --set 4.prompt="affiche sobre, fond crème, titre en gros caractères" \
    --set 9.noise_seed=42 --out out/poster.png

# composition pilotée par blocs (déterministe, bboxes en /1000 : [ymin,xmin,ymax,xmax])
printf '%s' "$(python3 - <<'EOF'
import json; print(json.dumps([{"bbox":[40,40,120,340],"type":"text","text":"CIFOR","desc":"logo","color_palette":["deep green"]}]))
EOF
)" > /tmp/bboxes.json
python3 comfy_client.py workflows/ideogram46_blocs.json \
    --set-file 4.bboxes=/tmp/bboxes.json \
    --set 4.width=1024 --set 4.height=1448 \
    --set 9.width=1024 --set 9.height=1448 \
    --set 10.width=1024 --set 10.height=1448 --out out/affiche.png

# retouche / édition (source + références par slot « image 2 »)
python3 comfy_client.py workflows/ideogram46_edit.json \
    --upload ma_photo.png=cifor/source.png \
    --set 7.value="Add the woman from image 2 standing in the foreground ..." \
    --set 8.value=true --out out/edit.png

# upscale : ESRGAN ×4 (10-14 s, GAN) ou SeedVR2 (génératif, ~7 min pour ×4)
python3 comfy_client.py workflows/upscale_x4.json \
    --upload source.png=cifor/source.png --set 2.image=cifor/source.png --out out/x4.png
python3 comfy_client.py workflows/seedvr2_upscale.json \
    --upload source.png=cifor/source.png --set 3.image=cifor/source.png --out out/seedvr2.png --timeout 1800
```

`--out` télécharge l'image **et** écrit `out.png.manifest.json` (URL, prompt_id, durées,
surcharges, graphe exact) : c'est la trace de reproductibilité à joindre.

## Modèles disponibles (machine DeepLearning1, GPU1)

- `diffusion_models/ideogram_4.6_bf16.safetensors` (18,6 Go) — défaut, le seul validé ; `ideogram_4.6_int8_convrot.safetensors` (9,6 Go) = essai de vitesse, non retenu; `seedvr2_3b_int8_convrot.safetensors` (3,2 Go)
- `text_encoders/qwen3vl_8b_bf16.safetensors` (17,5 Go) (variante int8 présente) ; `loras/qwen3vl_8b_ideogram_4.6_magic_prompt_lora_bf16.safetensors`
- `vae/flux2-vae.safetensors`, `vae/seedvr2_ema_vae_fp16.safetensors`
- `upscale_models/RealESRGAN_x4plus.safetensors`

Pas d'autre checkpoint texte→image : demander avant d'en installer (disque `/` limité, poids dans
`/mnt/data`, jamais sous `/home`).

## Temps mesurés (à budgéter, une seule file)

- 768² t2i : ~150 s ; 1024²/1024×1448 12 pas : ~200–230 s ; 2 Mpx (1728×1152) : ~230 s (blocs) /
  ~385–460 s (edit magic prompt ON) ; SeedVR2 ×4 sur 1152×768 → 4608×3072 : ~443 s ;
  ESRGAN ×4 : 10–14 s.
- Le modèle Ideogram (~45 Go en VRAM après staging bf16→fp32) évince SeedVR2/ESRGAN du GPU1 ;
  rechargement au render suivant (~19 s).
- GPU0 de cette machine = `qwen4-engine` (llama.cpp 8080) : jamais touché par ComfyUI.

## LTX-2.5 : vidéo audio→visage (lipsync) — 100 % local, zéro facturation

Depuis le 18/12, un second graphe : `workflows/ltx25_lipsync.json` (format API, même client).
**Piège identifié le 18/12** : les nœuds `LtxApi25*` (`comfy_api_nodes.nodes_ltxv`) visibles
dans `/object_info` sont des nœuds partner cloud facturés à la seconde via Comfy Org, livrés par
défaut avec ComfyUI — cette instance ne les utilise pas et n'a **aucune clé Comfy Org**. Notre
chaîne LTX est entièrement locale (poids dans `/mnt/data/comfyui/models`, GPU1).

- Chaîne : avatar + voix → `LTXVAudioVAEEncode` → `LTXVConditioning` (24 fps) → passe base en
  demi-résolution → `LTXVLatentUpsampler` ×2 → passe refine → décodage vidéo+audio → MP4. Le
  visage est ancré par l'image d'entrée (`LTXVImgToVideoInplace`) ; seeds fixes via `RandomNoise`
  (nœuds 19 et 29).
- Entrées : `5.image` (avatar), `6.audio` (voix), `7.text`/`8.text` (prompts positif/négatif),
  `11.width/height/length` (base = cible/2, multiples de 64, length = 24 × secondes),
  `19/29.noise_seed`. Exemple 960×960 / 5 s :
  `--upload avatar.png=avatar.png --upload voix.wav=voix.wav --set 11.width=480 --set 11.height=480 --set 11.length=121`.
- Poids : `diffusion_models/ltx-2.5-22b-distilled-transformer-comfy-int8-convrot`,
  `text_encoders/gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot`,
  `vae/ltx-2.5-video-vae-bf16` + `vae/ltx-2.5-audio-vae-bf16` (+ variante video-conv),
  `latent_upscale_models/ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0`.
- Mesuré le 18/12 (960×960, 24 fps, 121 trames ≈ 5 s) : **321–398 s par job**, file unique.
  Chunks de 20 s non mesurés. Audio WAV validé, FLAC à confirmer.
- Soumission directe via tunnel autorisée (un job à la fois) ; Xavier pilote les deux agents,
  pas de conflit GPU attendu (Qwen4 = GPU0, ComfyUI = GPU1).

## Règles de prompt qui viennent d'une mesure (détail : references/)

1. **Blocs** : chaque élément `{bbox: [ymin,xmin,ymax,xmax] /1000, type, text, desc, color_palette}`.
   Des `{x,y,width,height}` en pixels → métadonnées perdues et texte en pseudo-langage.
   `text` n'est gardé que si `type == "text"` ; un logotype en `obj` rend la palette.
   Jeu de blocs incomplet → le modèle remplit des paragraphes absurdes.
   `editor_state` doit être la chaîne `"[]"` ; garder `style="none"` et mettre le style dans `aesthetics`.
2. **Magic prompt ON** pour une insertion décrite courtement ; **OFF** (littéral) pour une
   retouche ciblée ou des boîtes positionnées.
3. **Échelle** : le modèle ne transfère pas l'identité faciale d'une image de référence (pose/tenue/
   lumière seulement). Sous ~120–150 px de visage il invente. Visages nets seulement pour 1–2
   personnes au premier plan.
4. **Source/références** : multiples de 32 ; `retoucher`/graphe edit ne redimensionne pas.
5. **Composition** : pas de CFG → pas de prompt négatif (convertir les interdits en prescriptions
   positives) ; valeurs en anglais, chaînes affichées en français ; 9–11 blocs max ; QR codes et
   micro-typo composés en post (PIL), pas par le modèle ; pas de hex dans `color_palette`.
6. **Décors** : partir du lore CIFOR (`CIFOR/contexte/Lieux — briefs visuels par campus.md`), pas
   d'un cliché ; niveau d'équipement « financé » ; mixité écrite en nombres.
7. `ideogram46_blocs.json` : penser à harmoniser `width/height` sur les nœuds 4, 9 et 10
   (CreateBoundingBoxes, Ideogram4Scheduler, EmptyFlux2LatentImage).

`references/ideogram-4.6.md` (topologie API, édition, planches de référence),
`references/upscale.md` (SeedVR2/ESRGAN), `references/composition-editoriale.json` (composition
de départ, grille asymétrique 62/38).

## Limites du service

- **File unique** : les jobs de tous les clients s'enchaînent (pas de parallélisme GPU).
- **Pas de stockage durable** : les PNG produits restent dans `~/comfyui/output/` de la machine
  distante — télécharger avec `--out` puis supprimer ou purger.
- **Machine à allumer** : les poids (≈60 Go) vivent sur DeepLearning1 ; IP en DHCP
  (`172.22.243.92` aujourd'hui — si elle change, le tunnel casse).
- **Validation** : un média destiné au pupitre CIFOR suit le circuit `documents` (déclaration +
  empreinte + acte de validation) côté orchestrateur local ; le kit distant ne fait que produire
  l'image et son manifeste.
