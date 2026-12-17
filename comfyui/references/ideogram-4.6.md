# Ideogram 4.6 dev — référence locale (mesuré 14/12/2026)

## Dépôts et tailles réelles (API HF `?blobs=true`)

| variante | transformer | text encoder (Qwen3-VL-8B) | LoRA magic prompt | VAE | total |
|---|---|---|---|---|---|
| `ideogram-ai/Ideogram-4.6-dev` (bf16) | 18,6 Go | 16,3 Go | 2,9 Go | 168 Mo | **38,0 Go** |
| `…-fp8` | 9,2 Go | 8,8 Go | 2,9 Go | 168 Mo | **21,2 Go** |
| `…-nf4` | 5,7 Go | 5,0 Go | 2,9 Go | 168 Mo | **14,3 Go** |

Les trois sont **gated: auto** → token HF + acceptation de licence (bouton *Agree*) ; sans ça l'API répond **401**. Licence 4.6 = **non commerciale**.

## Fichiers utiles dans le dépôt
`model_index.json`, `transformer/{config.json,diffusion_pytorch_model-*.safetensors,index.json}`, `text_encoder/…`, `vae/diffusion_pytorch_model.safetensors`, `magic_prompt_lora/{adapter_model.safetensors,lm_head.safetensors,tokenizer,system_prompts.json}`, `tokenizer/`, `scheduler/scheduler_config.json`. `assets/*` = images de démo, à exclure du téléchargement.

## Caption JSON
- Text-to-image : `{…, "compositional_deconstruction": {"elements": [{type, text, desc, color_palette, bbox?}]}}` ; `ELEMENT_KEYS = ("type", "text", "desc", "color_palette")`.
- Édition (`instruction_caption`) : `high_level_instruction` + `content_change_instructions`, `content_that_stay_the_same`, `style_change_instructions`, `style_that_stay_the_same`, plus `target_canvas` en ratio `W:H`.
- Le magic prompt est un **Qwen3-VL-8B + LoRA** livré dans le dépôt ; il est nécessaire de toute façon comme text encoder (il encode le caption pour le transformer), donc pas de demi-téléchargement possible.
- Contraintes de taille : ≤ 4096×4096 px au total, chaque côté ≥ 256, ratio ≤ 6:1 ; références redimensionnées sur une grille de 32 px, ≤ 20 480 tokens de référence au total.

## Réglages de sampling (preset 4.6)
12 pas, `mu=1.25`, `std=2.25`, `alpha=0.25`, **sans CFG**, sampler `euler` avec les SIGMAS du nœud `Ideogram4Scheduler`. `V4_6_TURBO_12` est le seul preset.

## Édition / retouche (`ideogram46_edit.json`)

**Source de vérité** : le template officiel (format UI) `comfyui_workflow_templates_json/templates/image_ideogram_4_6_image_edit.json` dans le venv ComfyUI — ses `MarkdownNote` documentent le câblage. L'équivalent API du dépôt CIFOR : `~/comfyui/cifor_workflows/ideogram46_edit.json` (nœuds : 5 source, 6 GetImageSize, 7 prompt, 8 bool magic, 9 MagicPrompt, 10 Switch, 11 CLIPTextEncode, 12 ReferenceMultiLatent, 14 scheduler, 15 noise, 19 Snapback, 20 SaveImage, 21+ références LoadImage ; cf. `_IDS["edit"]` et `_PREMIER_REF` dans `orchestrateur/media.py`).

### Topologie — la source passe trois fois
1. `LoadImage` (source) → `GetImageSize` : largeur/hauteur alimentent `Ideogram4Scheduler` et le magic prompt.
2. `Ideogram46MagicPrompt` lit source + références ; son caption passe par `ComfySwitchNode` (`PrimitiveBoolean` : on_true = caption réécrit, on_false = prompt verbatim) → `CLIPTextEncode` avec le **CLIPLoader sans LoRA**.
3. `ReferenceMultiLatent` (`positive` = ce conditioning, `vae` **obligatoire** — sans lui les images sont ignorées en silence, `resolution="keep resolution"`) encode réellement les références et fournit le latent (sortie 2 `empty_latent`) au `SamplerCustomAdvanced`.
4. `BasicGuider` prend le modèle du `UNETLoader` direct ; sampling identique (12 pas, mu 1.25, std 2.25, alpha 0.25, euler).
5. `VAEDecode` → `Ideogram46Snapback(image=decode, reference=source d'origine, change_threshold=15, blur=8, feather=60, shade_match=true)` → `SaveImage`. Snapback ne reçoit **que** l'image éditée, jamais une référence.

### JSON API — entrées dynamiques à plat
- **Slots de `LoraLoader`** : sortie 0 = MODEL, sortie 1 = CLIP. Brancher le `clip` du magic prompt sur `["4", 0]` (l'index du nœud LoraLoader, 1 pour CLIP) n'échoue qu'au `POST /prompt` (HTTP 400 `return_type_mismatch … received_type(MODEL) mismatch input_type(CLIP)`, dans `node_errors`). `run.py` affiche seulement `HTTP Error 400: Bad Request` : pour déboguer un graphe neuf, poster le JSON directement et lire le corps de la 400.
- `COMFY_DYNAMICCOMBO_V3` : la clé porte la valeur du choix (`"resolution": "keep resolution"`).
- `COMFY_AUTOGROW_V3` : une clé pointée par image. **Décalage à connaître** : `ReferenceMultiLatent` (TemplatePrefix `image`) commence à `images.image0` = source, `images.image1` = réf 1… ; `Ideogram46MagicPrompt` (names explicites) commence à `images.image1` = source, `images.image2` = réf 1… Même liste dans les deux, même ordre.
- Le template officiel insère un `ResizeImageMaskNode` avant tout (défaut « stretch to multiple » = légère déformation) : inutile quand source et références sont déjà en multiples de 32 (896×1120, 1152×768) ; le sauter donne un graphe API plus simple et ne perd pas de pixels. `retoucher()` refuse les images non multiples de 32.
- ComfyUI ne lit que son dossier `input/` : les images sont copiées sous un nom déterministe `cifor/<asset>-source-<sha12>.png` (préfixe + empreinte courte, sans écrasement).

### Coûts et promesses mesurés (Turing bf16, 1152×768, 12 pas)
- Magic prompt ON : ~210–265 s ; OFF : ~142 s.
- Snapback : insertion d'un portrait → ~2 % des pixels modifiés de plus de 20 niveaux ; retouche d'un vêtement → ~1.4 % ; le reste de la photo est identique au pixel près.
- Retouches successives : le visage s'érode légèrement (ombre, expression) ; à l'échelle d'une scène (~60 px de visage) la *ressemblance* n'est pas tenue — voir « Identité » ci-dessous.
- À 1728×1152 (2 Mpx) : blocs ~226 s ; edit magic prompt ON ~385–410 s ; Snapback ~7 % de pixels touchés sur un ajout de personne.
- **Identité faciale : non transférée.** Mesuré sur trois configurations — replace d'une formatrice à ~70 px puis ~250 px de visage, add dans un espace vide (~250 px), et passe ciblée « change only her face to match image 2 » (0,21 % de pixels modifiés, sans effet) : le visage de la référence n'est jamais reproduit. La référence agit sur pose, tenue, lumière, teinte ; le visage est regénéré à partir du prompt. Ne pas promettre « la formatrice est Awa » sans un étage de face-swap (ReActor / PuLID / InstantID). Corollaire éditorial : nommer une personne sur un visuel seulement si le visage est effectivement le sien.
- Un prompt interrompu (`POST /interrupt`) remonte en `ComfyUI a échoué : []` — c'est un run annulé, pas une panne. Après coquille dans un prompt, relancer avec l'asset_id identique n'écrit rien (l'asset n'existe qu'à la fin).
- Prompt d'ajout recommandé dans une scène vide : « Add the woman from image 2 standing in the left foreground on the empty tiled floor near the open door, close to the camera, framed from the waist up, body three-quarter towards the right, head turned towards the camera with a natural gentle smile; she wears a plain light blouse and holds a sheet of paper in one hand. Keep the learners, desks, walls, windows and door unchanged. »
- Désigner les références par slot dans le prompt (« the woman from image 2 ») ; décrire le changement, pas toute la photo ; nommer qui doit rester (« keep the other woman with the headwrap unchanged »). Une cible vague remplace la mauvaise personne — changer le seed du magic prompt change le caption réécrit et le résultat.
- Plus de deux références : enrichir aussi le prompt général, sinon les références restent à leur place.
- Placement par boîtes : désactiver le magic prompt (il perd les descriptions de boîtes et place mal le texte).

### Planches de référence (4 vues) — recette mesurée 16/12/2026

**Pourquoi** : la référence ideogram est lue par le modèle comme un guide de pose/tenue/lumière. Un portrait de fiche de face (selfie, buste serré) ne contient aucun trois quarts → l'ajout en scène ressort de face ou approximatif. Une planche multi-angles donne l'angle, et la tenue, sans qu'il faille les demander par le prompt.

**Recette** (orchestrateur, graphe edit) :
- canvas vide persistant : `/home/xanicola/comfyui/assets/blanc_1728x1152.png` (RGB gris clair 232/230/226, 1728×1152 — multiples de 32, surface ≤ 4096²). Le chemin absolu est accepté par `retoucher()` et consigné tel quel dans `entrees`.
- `retoucher('PLANCHE-<NOM>', source=BLANC, references=[portrait], magic_prompt=True, seed=<n>, snapback={"change_threshold": 0.0, "blur": 0.0, "feather": 0.0})`. **Snapback doit être neutralisé** : laissé aux défauts (15/8/60), il restaure le canvas gris et la planche ne se peint pas. Les noms de champs sont ceux de `Ideogram46Snapback` (`change_threshold`, `blur`, `feather`, `shade_match`).
- prompt type (avec âge et nationalité tirés de la fiche) :
  `Create a character reference sheet on a plain light-grey studio background, four panels side by side in one row, the same {woman|man} as in image 2 in every panel: panel 1 face front looking at the camera, panel 2 face three-quarter turned to the left, panel 3 face three-quarter turned to the right, panel 4 waist-up front view smiling. {Subject} is a {age}-year-old {nat} {who}, exactly the same person as in image 2: same face, same hair and same clothes as in image 2. Even soft studio lighting, sharp focus, no text, no labels, no watermark.`
- coût mesuré : **~420–460 s** par planche à 1728×1152 (à lancer en background, cf. SKILL.md), sortie 1728×1152 ; seeds 5001 pour la première, 5101+ pour la série.
- lot : script `~/comfyui/cifor_workflows/planches.py` (dictionnaire `PERSONAS` : asset_id, fichier portrait, civilité, âge, nationalité ; boucle `retoucher()`, un échec n'arrête pas la série ; lancement `PYTHONPATH=. .venv/bin/python ~/comfyui/cifor_workflows/planches.py` depuis `~/CIFOR`). Assets : `PLANCHE-CAIO-NASCIMENTO`, `-ELODIE-CHARPENTIER`, `-ETIENNE-ROUSSEL`, `-LUDIVINE-PEYRAT`, `-MOUSSA-DIARRA`, `-RANA-KHOURY`, `-RENATA-CARDOSO`, `-ROMAIN-LEFEVRE`, `-TAREK-ELSAYED` (+ `PLANCHE-AWA-SOW` fait à la main, seed 5001).

**Résultat et limites** : la planche est cohérente (même femme, même blouse) mais c'est une **version idéalisée** de la persona — visage plus fin, pommettes plus marquées que la photo réelle. L'utiliser ensuite comme référence de l'ajout en scène (`retoucher(source=scène vide, references=[planche], prompt="Add the woman from the reference sheet (image 2) … same colourful patterned blouse")`, seed 4004) donne le trois quarts et la blouse d'origine, visage plus proche de la planche que de la photo réelle : la chaîne selfie → planche → scène dérive d'un cran à chaque étage. Pour resserrer, réécrire le prompt de la planche sur les traits réels (« round face, full cheeks, broad nose, exactly the woman in image 2 ») et comparer des seeds voisins ; faire valider la planche retenue comme visuel canonique au pupitre.

**Récupération après timeout d'une commande foreground** : le run ComfyUI survit au wrapper. `media._requete(f"/history/{pid}")[pid]` → liste d'images, `media._telecharger(img, media.MEDIA / f"{asset_id}.png")`, puis reconstruire `media.Asset(...)` (secondes = `execution_success.timestamp - execution_start.timestamp` en secondes, `entrees` = les champs du prompt) et appeler `media._noter_manifeste(asset)` + `media.declarer(asset)`.

## Notes licence/host
- Le dépôt publie aussi `system_prompts.json` : les prompts système du magic prompt, utilisables pour faire écrire le caption par un **LLM local** (qwen4 sur 8080) plutôt que par le LoRA.
- Safety screening du CLI officiel passe par Hive (clés API) ; sans clé, `run_inference.py` avertit et continue. Ce n'est pas branché dans ComfyUI.
