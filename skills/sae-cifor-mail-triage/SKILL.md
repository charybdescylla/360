---
name: sae-cifor-mail-triage
description: "Trier les mails étudiants SAÉ CIFOR (alias formateur)."
version: 1.0.0
author: Hermes Agent
license: MIT
tags: [pedagogie, sae, cifor, mail, triage, moodle, verification]
---

# Triage des mails d'étudiants SAÉ CIFOR (alias formateur)

Un étudiant (freelance CIFOR) écrit à un alias institutionnel de la simulation (`pole-formateur-cifor…`,
`ipsenior-cifor…`) à propos d'un « module de l'UE xx ». Ce skill trie le mail, vérifie les ressources et
produit le doc de synthèse pour le transfert au formateur incarné.

## Règles permanentes

- **Le nom d'UE dans le mail désigne l'archive de mission livrée dans la SAÉ, pas le cours réel UCA.**
  Chercher dans `Workspace Hermes/CIFOR_M1/archive_etudiants/`, jamais dans les dossiers `UEs/` du vault.
- **La CLÉ ENSEIGNANT (`CLE_enseignant_scenarios_naifs.md`) ne se distribue jamais et ne se cite jamais**
  dans une réponse destinée aux étudiants.
- **Ne jamais trancher la conception à la place de l'étudiant** : évaluation, durée, curatelle et
  activités formatives sont les défauts plantés du scénario naïf — l'arbitrage d'ingénierie est sa
  responsabilité. Le formateur-client ne donne que son **intention pédagogique** (objectifs de sortie,
  non-négociables).
- **Sortie = doc de synthèse daté** dans le workspace
  (`TRAITEMENT_mail_<expéditeur>_<module>_<date>.md`). Ne rédiger ni réponse mail ni transfert sans
  demande explicite de l'utilisateur.
- **Les trous de livraison de l'équipe font partie du jeu de la SAÉ** : ne pas les annoncer
  d'office aux étudiants. Traiter en « wait and see » — fournir la ressource manquante seulement à qui
  la demande ; le trou se documente dans le doc de synthèse (C2 IP senior), pas dans le mail étudiant.
- **Brouillon de réponse à l'étudiant = 3 sections dans l'ordre** : ① ressources fournies (matériaux
  vérifiés, chiffres mesurés) ; ② recadrage freelance (la conception — quiz, curatelle, durée —
  est le périmètre de l'étudiant, le client n'a pas les réponses toutes faites) ; ③ annonce du
  transfert des questions d'intention au formateur, réponse attendue en copie.
- **Registre du brouillon (double correction de l'utilisateur) : ferme sur le fond, doux sur la
  forme.** Fermeté : ne pas servir la conception, et **limiter le transfert au formateur à ~3
  questions d'intention maximum** — le formateur-client est un enseignant qui a son propre métier à
  conduire, pas une équipe d'ingénierie pédagogique ; le reste des questions de l'étudiant revient à
  l'étudiant. Douceur : ouverture valorisante sur le travail déjà fait, recadrage justifié par la
  raison (« c'est votre valeur ajoutée », « vous gardez la main, je sécurise ») et jamais assené,
  faits présentés neutres (« ces questions n'existent pas encore » ≠ reproche). L'utilisateur ne veut
  pas faire pleurer ses étudiants : un recadrage sec est refusé, un recadrage sans fond est refusé
  aussi — les deux doivent coexister. Déposer dans Drafts
  via IMAP APPEND avec `From` = alias récepteur et `Cc` = ipsenior (gabarit §1 du skill
  `email-workflow`, fichier `draft-with-cc.md` dans ses references), `--dry-run` d'abord,
  rapporter l'UID, jamais d'envoi.
- **Réutiliser les dossiers TRAITEMENT déjà instruits sur le même module** : chercher les
  `TRAITEMENT_mail_*.md` du workspace (search_files target='files') avant d'investiguer — les mails
  d'étudiants différents sur un
  même module posent souvent les mêmes questions de ressources (liens, ouvrages, scans) ; les réponses
  vérifiées existent déjà, à recouper, pas à re-mesurer. Un trou signalé par un étudiant et redemandé
  par un autre est un **trou d'équipe à matérialiser pour tous les freelances du module**, sinon la
  demande revient une troisième fois.
- **Vérifier d'abord si le mail a déjà reçu une réponse** : lister le dossier Sent de l'alias
  (`himalaya envelope list -f "Sent/Envoyé de pole-formateur-cifor.inspe@uca.fr"`) avant de rédiger —
  les fils de la SAÉ courent en parallèle et un envoi antérieur a pu traiter le mail.
- **Le doc de synthèse intègre un triage 3 voies** (demande récurrente de l'utilisateur) :
  **C1 formateur-client** = intention pédagogique + non-négociables + matière que lui seul détient ;
  **C2 IP senior** = cadrage CDC (7 h, jalons, charte, NDA), ancrage site/personas, et **trous de
  livraison de l'équipe** ; **C3 freelance (étudiant)** = toute la conception (curatelle, chunking,
  séquencement, évaluation, archivage) — à recadrer poliment, pas à servir.

## Matériaux à consulter avant de répondre

| Matériau | Chemin (sous `CIFOR_M1/`) | Donne |
|---|---|---|
| Archive livrée | `archive_etudiants/mission_<x>/` | ce que l'étudiant a réellement reçu |
| Extraction du cours original | `Formations_ressources/<formateur>/cours_extract/` → `LIENS.md`, `LISEZMOI.md` | liens externes du cours source, mapping vidéos↔Opencast |
| Scénario naïf éditable | `_outils_archives/scenarios/scenario_*.md` | ce que le formateur a écrit |
| Charge mesurée / curatelle | `HARMONISATION_formations_presentiel.md` | durées vidéo, pages PDF, cœur vs approfondissement |
| 🔒 CLÉ ENSEIGNANT | `CLE_enseignant_scenarios_naifs.md` | défauts plantés — lecture interne uniquement |

## Classification de chaque question (le triage)

1. **Question de ressource** (lien manquant, ouvrage à identifier, confirmation d'un document) →
   répondable depuis les matériaux : le client fournit ses ressources, c'est légitime dans le jeu.
2. **Question de conception** (évaluation notée, durée, curatelle, activités formatives) → zone des
   défauts plantés : préparer les arbitrages à transférer au formateur incarné (intention +
   non-négociables), pas des réponses toutes faites. Le formateur-client n'a **jamais rédigé** de contenu
   d'évaluation (questions de quiz, corrigés, grilles) : une demande de transmission de telles questions
   est un recadrage vers le freelance, pas un transfert.
3. **Vrai trou** (ressource citée dans le cours original **sans lien** — déjà morte à la source) →
   proposer un candidat documenté, le faire valider par le formateur, puis **archiver localement**
   (canon : ne pas dépendre d'un lien public).

## Techniques de vérification des ressources

- **Titre d'une vidéo YouTube** : la page brute ne rend pas le titre ; vérifier via oEmbed —
  `curl "https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=<id>&format=json"`.
- **Ouvrage cité par sa seule couverture** (étiquette image d'un cours Moodle) : extraire le `<img src>`
  du `label.xml`, `vision_analyze` la couverture, recouper par recherche web (titre + éditeur).
- **« Est-ce bien LA ressource X ? »** : vérifier le **placement** dans le `.mbz` — le label qui précède
  immédiatement la ressource dans la `<sequence>` de la section nomme la rubrique (un journal scolaire
  sous la rubrique Freinet **est** la ressource Freinet).
- **« Silences dans les capsules »** : mesurer avant de répondre —
  `ffmpeg -af silencedetect=noise=-35dB:d=5` (plateaux audio) + `-vf freezedetect=n=-40dB:d=10` (image
  figée) ; puis extraire des frames espacées (`-ss <t> -frames:v 1`), les monter en mosaïque (PIL) et
  `vision_analyze` la mosaïque pour caractériser le contenu (diaporama commenté = plateaux de slides, pas
  d'intervenant filmé).
- **Parsing d'un `.mbz` Moodle** : `gunzip -c x.mbz | tar -x` ; sections dans `sections/*/section.xml`
  (`<sequence>` = IDs ordonnés), activités dans `activities/<type>_<id>/<type>.xml` (nom + intro HTML,
  liens `href` dans l'intro). Les liens d'un cours mort se retrouvent là, pas dans les `.md` extraits
  (qui ne gardent que les étiquettes).
- **Intégrité du package livré vs scénario** : `unzip -l packages_freelances/mission_<x>_<site>.zip` et
  comparer aux ressources annoncées dans le scénario — une ressource décrite dans le scénario et absente
  du zip (étude de cas, vidéo socle) est un **trou de livraison de l'équipe** (à corriger côté IP senior,
  notifier l'étudiant), pas une question de l'étudiant.

- **Accessibilité des liens externes cités** : `curl -s -o /dev/null -w "%{http_code}" -L <url>` —
  SharePoint personnel = 403 (lien protégé, canon T8 : demander le contenu au formateur puis archiver) ;
  Vimeo / tube Canopé = 200.
- **Structure d'un diaporama PDF** (pour répondre à « quels slides sont essentiels ») : pymupdf, texte
  par page + `get_images` par page ; slides image-only → mosaïque PIL + `vision_analyze` ; URLs vidéo
  extraites du texte par regex puis identifiées via oEmbed.
- **Texte d'un `.docx`** : `zipfile` → lire `word/document.xml`, stripping regex des balises (aucune
  dépendance Word requise). Durées vidéo : `ffprobe -show_entries format=duration`.

## Pièges

- **Réviser un brouillon = en déposer un nouveau, jamais écraser** : la suppression IMAP est bloquée
  sur ce compte Zimbra, donc chaque version successive d'un brouillon reste dans Drafts. Après
  l'envoi du bon UID, **lister explicitement les UIDs obsolètes à purger manuellement depuis Zimbra**
  dans le compte-rendu — sinon l'utilisateur envoie une version périmée.
- **Les IDs d'enveloppe IMAP ne sont pas uniques entre dossiers** : lire un mail listé depuis un dossier
  d'alias avec `himalaya message read <id> -f <dossier>`, jamais sans `-f`.
- **Un mail légitime dans le jeu de la simulation** (l'étudiant écrit au pole-formateur comme concepteur
  à son client) n'est pas une escalade : trier, ne pas transférer mécaniquement à l'enseignant réel.
- **Le contrôle `check_archive_coherence.py` ne voit que les mentions de FICHIERS** (`mot.pdf|.docx|.mp4`) : une ressource annoncée en prose dans le scénario (« une étude de cas, par X ») sans nom de fichier est un trou de livraison **invisible** au contrôle. Vérifier les annonces en prose du scénario contre le contenu du `.zip` (cas réel : étude de cas Inde absente des 5 packages laïcité). Ne jamais conclure « 0 pendante » = « tout est livré ».
- **Logo/visuel signalé par un étudiant** : extraire l'image embarquée du PDF (pymupdf `page.get_images`
  + `extract_image`) pour documenter, mais ne JAMAIS trancher l'identification soi-même — les logos
  embarqués sont souvent trop dégradés pour une lecture fiable (petit PNG 2 couleurs → lecture
  automatique contredite par l'utilisateur). L'identification se confirme avec le formateur concerné ;
  la réponse à l'étudiant porte sur le **fond** : remplacement par la charte légitime + mention de la
  source à conserver (crédit scientifique), sans statuer sur l'identité du logo.
- **Répondre sur les silences/charges sans mesurer = réponse inventée** : les durées et plateaux se
  mesurent (ffmpeg), la curatelle de référence existe déjà (HARMONISATION) — citer des chiffres mesurés.
- **Ne pas valider une affirmation de l'étudiant sur un document sans l'ouvrir** : contenu d'un docx,
  logo d'un PDF, nombre d'évaluations — tout se vérifie dans le fichier livré (les deux « évaluations »
  d'un module peuvent être une formative et une terminale de natures différentes).
