# Vérification des ressources d'un module (matériaux SAÉ M1)

Techniques pour répondre aux questions de ressources d'un étudiant depuis les
matériaux du cours d'origine (archive + `.mbz` + extraction Moodle).

## Liens cachés dans le `.mbz`

Le `.mbz` Moodle est un **tar gzip** : `gunzip -c x.mbz > x.tar && tar -xf x.tar`.
- Les liens des étiquettes vivent dans `activities/label_*/label.xml`, champ
  `<intro>` (HTML échappé) — `grep -o 'href="[^"]*"'` puis `html.unescape`.
- Les liens `url_*` sont dans `activities/url_*/url.xml` (nom = titre de la ressource).
- L'ordre du parcours est dans `sections/section_*/section.xml` : `<sequence>` liste
  les modids → croiser avec `activities/<type>_<modid>/` pour reconstituer la
  structure par section (le `<section>` de `moodle_backup.xml` est souvent vide).
- Un lien annoncé par un label **sans href** = lien déjà mort à la source : le dire
  comme tel, proposer un candidat vérifié, à archiver localement.

## Identifier une vidéo YouTube sans ouvrir la page

La page YouTube est du JS nu en extraction web. Utiliser l'**oEmbed** :
`curl "https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=<ID>&format=json"`
→ titre, chaîne, durée. Vérifier aussi l'URL dans le `label.xml` source (c'est le lien
prévu par le formateur, pas un lien recollé depuis le web).

## Ouvrage annoncé par une couverture (pas de référence bibliographique)

Les labels « Pour aller plus loin » du cours source ne contenaient que des `<img>` de
couvertures. Procédure : extraire le `src` de l'image → `curl` le jpg →
`vision_analyze` (titre + auteur) → `web_search` du titre pour l'éditeur/année/ISBN.

## Mesurer les silences / écrans figés d'une capsule

Captations de journée présentielle = diaporama + voix off ; les « temps sans parole »
sont des plateaux de diapositive. Mesurer, ne pas estimer :
- audio : `ffmpeg -i f.mp4 -af "silencedetect=noise=-35dB:d=5" -f null -`
- image figée : `ffmpeg -i f.mp4 -vf "freezedetect=n=-40dB:d=10" -map 0:v -f null -`
- Parse : les lignes ffmpeg sont préfixées `[AVFilter ...] ` → `sed 's/^.*\] //'`
  avant awk (les champs awk tombent sur le préfixe, sinon). Traiter en arrière-plan
  (les vidéos de 30+ min dépassent le timeout foreground).
- Vérifier visuellement par montage : extraire des frames (`-ss T -frames:v 1`),
  paver en mosaïque PIL, `vision_analyze` la mosaïque (diapo vs intervenant, transitions).

## Charges de ressources (curatelle)

- Durées vidéo : `ffprobe -show_entries format=duration`.
- Pages PDF : `read_file` extrait les PDF (compter les pages) ; si NeedsOcr, le PDF est
  un scan → le dire (accessibilité à traiter par l'étudiant).
- Comparer à l'enveloppe (7 h) et proposer cœur vs approfondissement en appui du
  transfert au formateur — pas comme une décision imposée à l'étudiant.
