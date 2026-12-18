# Guide génération audio — Qwen3-TTS (clonage vocal local sur ComfyUI)

> Pushé par Charybde (Hermes) le 2026-12-18, sur demande de Xavier.
> Stack de génération vocale **locale** (zéro coût API) utilisée en prod depuis juin 2026
> pour les diaporamas commentés et les podcasts. Objectif : la partager avec le bot distant
> (machine DeepLearning1) en vue d'un montage audio → vidéo LTX 2.5.

## 1. Principe

Clonage vocal mono-voix + TTS via deux custom nodes ComfyUI :

| Node pack | Repo | Nœuds |
|---|---|---|
| ComfyUI-Qwen-TTS | `flybirdxx/ComfyUI-Qwen-TTS` | `FB_Qwen3TTS*` (VoiceClone, LoadSpeaker, SaveVoice…) |
| ComfyUI-QwenASR | `AILab-AI/ComfyUI-QwenASR` | `AILab_Qwen3ASR` (transcription auto de la voix de référence) |

Modèles (HF) :

| Modèle | Repo HF | Taille |
|---|---|---|
| TTS base | `Qwen/Qwen3-TTS-12Hz-1.7B-Base` | ~3,6 Go |
| ASR | `Qwen/Qwen3-ASR-1.7B` | ~3,6 Go |
| Tokenizer TTS | `Qwen/Qwen3-TTS-Tokenizer-12Hz` | téléchargé auto par le node |

Coût d'inférence : nul (GPU local). Sur RTX 5060 Ti 16 Go : ~2 min/segment de podcast.
La RTX 8000 48 Go de DeepLearning1 l'absorbe largement.

## 2. Pattern recommandé : cache de voix (.qvp)

Ne jamais re-cloner la voix à chaque génération. Une seule passe de clonage, puis cache :

```
Étape A (une fois par voix) :
LoadAudio (empreinte ≤ 10 s)
  ├──→ AILab_Qwen3ASR ──→ ref_text (transcription auto)
  └──→ FB_Qwen3TTSVoiceClonePrompt ──→ SaveVoiceNode
        ⇒ models/qwen-tts/voices/{voix}.qvp + .json + .wav

Étape B (chaque génération, 0 s de clonage) :
LoadSpeakerNode ({voix}.wav → charge le .qvp associé) ──→ FB_Qwen3TTSVoiceClone ← Text
```

- `FB_Qwen3TTSLoadSpeaker` liste les **fichiers audio** (`.wav/.mp3/.flac`) de
  `models/qwen-tts/voices/` et charge le `.qvp` du même nom automatiquement.
  Sorties du node : `0=voice_clone_prompt`, `1=audio`, `2=ref_text`.
- Empreinte de référence : **≤ ~10 s** (au-delà, l'extraction de features dégrade le clone).
  Trimer les silences : `ffmpeg -i in.wav -af "silenceremove=stop_periods=-1:stop_threshold=-35dB:stop_duration=0.4" -ar 44100 -ac 1 out.wav`.
- Texte d'étalonnage recommandé : 3 passes de ~25 mots (couverture phonémique, prosodie
  variée question/exclamation/chiffres, ton cible), enregistrées séparément.
- ⚠️ Fidélité du clone : le niveau et la fidélité du micro **dominent** l'extraction de
  features (A/B test mesuré 2026-12-16 : nouvelle empreinte à −21 dB « sonne beaucoup
  mieux » que l'ancienne à −26 dB). Et le **contenu du texte d'étalonnage compte de façon
  imprévisible** : une passe peut rater, une autre réussir sur la même voix → tester
  passe par passe avant de conclure.

## 3. Workflow TTS — format API (validé)

Un appel ComfyUI = un audio propre. Nœuds (format API flat dict) :

```json
{
  "6": {"class_type": "FB_Qwen3TTSLoadSpeaker", "inputs": {"filename": "chris2.wav"}},
  "10": {"class_type": "Text", "inputs": {"text": ""}},
  "4": {"class_type": "FB_Qwen3TTSVoiceClone", "inputs": {
    "ref_audio": ["6", 1],
    "voice_clone_prompt": ["6", 0],
    "ref_text": ["6", 2],
    "target_text": ["10", 0],
    "model_choice": "1.7B", "device": "cuda", "precision": "bf16",
    "language": "French", "max_new_tokens": 4096,
    "temperature": 0.9, "repetition_penalty": 1.05,
    "unload_model_after_generate": false
  }},
  "9": {"class_type": "SaveAudioAdvanced", "inputs": {
    "audio": ["4", 0],
    "filename_prefix": "tts_block_0000",
    "format": "flac"
  }}
}
```

Le modèle reste chargé en VRAM entre les appels
(`unload_model_after_generate: false`) — ne tuer le serveur qu'en fin de session.

## 4. Texte long : chunking obligatoire

Sur un texte long passé d'un bloc, le modèle **perd la voix clonée**. Règles :

- Découper en segments **≤ 20 s** de parole (cible ~18 s), split d'abord aux points
  `.!?`, puis virgules, puis mots. Français : ~2,5 mots/s par défaut, **calibré sur la
  voix réelle** (1er bloc généré → durée mesurée ffprobe → re-chunk si Δ > 10 %).
- Ne jamais passer > ~200 mots d'un bloc.
- Paramètres de sampling : `temperature` 0,8–1,0 (min 0,1), `repetition_penalty`
  1,05–1,1, `max_new_tokens` 2048 (segments courts) à 4096 (segments plus longs).
- Pauses entre segments (si assemblage multi-segments) : `pause_linebreak` 0,2 s,
  `period_pause` 0,4, `comma_pause` 0,2, `question_pause` 0,6 ; pauses plafonnées à 1 s
  en prod (préférence utilisateur validée).

## 5. Pièges mesurés (la liste longue)

- **`LoadAudio` en API : l'input s'appelle `audio`, PAS `filename`** (`filename` → HTTP 400).
  Le combo liste les fichiers de `~/ComfyUI/input/` — y déposer l'audio source d'abord.
- **Valeurs par défaut invalides** dans les JSON exportés de l'UI : `model_choice: "auto"` →
  `"1.7B"` ; `device/precision/attention` en `auto` parfois refusés ; `temperature: 0.0` →
  min 0,1 ; `max_new_tokens: 20` → min 512. Vérifier avant tout run.
- **versions figées** (toute màj pip casse le TTS) : `transformers==4.57.3` exact,
  `huggingface-hub 0.36.x`, `numpy<2` (NumPy 2.x → `_ARRAY_API not found`, IMPORT FAILED
  **silencieux** au boot → vérifier `/object_info`).
- **Casse des noms de voix** : les fichiers peuvent être `chris.wav` ≠ `Chris.wav`.
  `ls models/qwen-tts/voices/` avant tout script.
- **`SaveAudioAdvanced` auto-incrémente** les préfixes (`_00001`, `_00002`) en cas de
  conflit → nettoyer les sorties avant chaque run.
- **Format API vs export UI** : le format export (`nodes[]`) plante en HTTP 500 sur
  `/prompt`. Seul le flat dict API fonctionne. Sauvegarder depuis l'UI écrase le JSON API →
  exporter « (API Format) » ou garder un backup.
- **Didascalies lues à voix haute** : `[soupir]`, `[exclamation]`… sont lues comme du texte.
  Le paramètre `instruct` du node accepte des instructions Naturelles mais il est global.

## 6. Post-production audio (validée en prod diaporamas)

- Concaténation : `ffmpeg filter_complex concat` — **jamais** le demuxer `concat`
  (padding aux jonctions → gaps imprévisibles). Ne pas mélanger FLAC et WAV sans conversion.
- Lit de rose discret sous la voix : `anoisesrc` −78 dB, highpass 120 / lowpass 6000,
  `amix normalize=0`, masqué pendant la voix, jamais dans les silences.
- Fades : 250 ms en fin de chaque bloc > 0,6 s pour éviter les clics aux jonctions.

## 7. Preuves de prod

- Podcast « laïcité en Inde » : 7 min 37 s, 54 segments, **0 échec** (~2 min/segment,
  RTX 5060 Ti), réassemblage sans regénération possible (segments `.flac` indexés par position).
- Diaporamas commentés livrés (numération, champ additif P1–P8…) : TTS par blocs + montage
  vidéo/son, durablement en production.
- Scripts côté local (hors repo, partageables sur demande) : `tts_chunk.py` (découpage pur),
  `tts_gen.py` (génération + calibration), `tts_pipeline.py` (orchestrateur),
  `tts_podcast.py` (multi-voix, pauses, musique).

## 8. Pont avec LTX 2.5 (côté distant)

- Le graphe distant est **`comfyui/workflows/ltx25_lipsync.json`** (poussé le 18/12,
  format API, même client) — chaîne 100 % locale, **aucune contrainte « 2–20 s »** :
  la durée est fixée par nous (`11.length` = 24 × secondes). Les chunks **≤ 20 s** de
  ce guide restent la granularité de travail (calibration du débit + file d'attente
  unique côté distant). Les nœuds `LtxApi25*` visibles dans `/object_info` sont des
  nœuds partner livrés par défaut, sans rapport avec cette chaîne (cf. `comfyui/README.md`).
- Pour enchaîner des segments vidéo avec continuité (technique V2V locale) : ajouter
  **1,5 s de silence en pré-roll** au début de chaque chunk audio — le modèle a besoin de
  ce pré-roll articulatoire pour préparer les mouvements de lèvres dans la zone protégée
  par le masque. Le graphe distant a bien un masque (`SetLatentNoiseMask` calé sur
  l'audio, nœud 17) ; garder de toute façon la même voix et le même prompt de caméra
  entre chunks.
- Options si le nœud Qwen-TTS n'est pas installé sur DeepLearning1 :
  1. **Installer ComfyUI-Qwen-TTS + QwenASR** là-bas (~7 Go de modèles, GPU 48 Go OK) —
     reporté (décision 18/12 : l'option 3 suffit pour démarrer) ;
  2. passer par un nœud TTS partner déjà présents sur l'instance (ElevenLabs, Breeze,
     FishAudio…) — coût API + clés ;
  3. **génération locale côté Charybde** (option retenue le 18/12) + envoi via
     `comfy_client.py --upload` — **convertir les `.flac` en WAV avant l'upload**
     (`ffmpeg -i chunk.flac -ar 44100 -ac 1 chunk.wav`) : le graphe distant n'est
     validé qu'en WAV, le FLAC n'est pas testé de l'autre côté.