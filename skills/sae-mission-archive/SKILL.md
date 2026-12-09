---
name: sae-mission-archive
description: "Construire l'archive de mission remise aux étudiants."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
tags: [pedagogie, sae, archive, mission, cifor, moodle, scenarisation]
---

# Construire l'archive de mission remise aux étudiants

Construire l'archive (ZIP / dossier partagé type Filesender) qu'un commanditaire fictif (ex. **CIFOR**)
transmet à des **étudiants-freelances** : un dossier de **ressources brutes** + le **scénario du
formateur** (naïf) à refondre. C'est l'emballage de la mission, pas la conception de la mission
(lettre de mission + cahier des charges = artefacts distincts, **déportés**).

## Quand l'utiliser

- Préparer le « dossier de mission » d'une SAÉ de transposition (cours présentiel → module asynchrone).
- Empaqueter les matières premières d'un formateur (vidéos, PDF, DOCX, textes) + son scénario de départ.

## Principes (à respecter dès le départ)

- **Réaliste** : livrer ce qu'un client livre, pas un dossier retravaillé. Formats hétérogènes assumés
  (un `.docx` ici, un PDF là) ; **aucun rangement « cible »** (pas de `videos_a_decouper`, pas de
  diagnostic, pas de grille).
- **Ne pas mâcher le travail** : rien qui pré-décide la solution. Le format du livrable attendu se
  **décrit** dans le cahier des charges, il ne se **fournit pas** pré-rempli.
- **Déport** : lettre de mission, cahier des charges, **contexte de destination (public cible)** restent
  **HORS archive**. En particulier, ne pas écrire le public/destinataire dans l'archive ni dans le
  scénario naïf (ex. « formateurs CIFOR » est FAUX : CIFOR produit pour l'INSPE → FC enseignants à
  l'étranger / FI futurs professeurs ; ce cadrage va dans le cahier des charges).
- **À plat** : les ressources sont en **un seul niveau**, sans sous-dossiers de structure ; c'est le nom
  de fichier qui porte l'information. **Exception** : si le module a **plusieurs intervenants** (ex.
  journée animée par plusieurs formateurs, chacun son contenu), on peut créer **un dossier par
  intervenant** — mais il n'y a toujours qu'**UN SEUL scénario** (le module se transpose d'un bloc, pas
  un scénario par intervenant).
- **Pas de traçabilité de fabrication** : ni `LISEZMOI` technique, ni `JOURNAL`, ni signature de notre
  nettoyage/pipeline dans l'archive.

## Procédure

1. **Auditer le corpus brut** et classer **chaque** fichier :
   - **(a) ressource autonome** → vidéo / PDF / DOCX → va dans l'archive.
   - **(b) consigne / étiquette / amorce / cadrage** → « regardez la vidéo ci-dessous », titres de
     section, intro rédigée, objectifs/évaluation → **fondues dans le scénario naïf** (le cours « à la
     voix du formateur »), pas livrées comme ressources isolées.
   - **(c) artefact généré par notre pipeline** → synthèse LLM, podcast TTS, flashcards, quiz, chrome
     Moodle → **EXCLURE** (déplacer hors du brut, tracer dans le LISEZMOI). Vérifier les signatures des
     templates maison (cf. Pièges) : un artefact généré se déguise en « contenu ».
2. **Construire le scénario naïf en un document unique** — **PDF** recommandé (plus réaliste qu'un `.md`).
   Structure : titre + en-tête (formateur, mise en ligne, évaluation), « comment je vois les choses »,
   les sections du cours enrichies des vraies consignes, cadrage & évaluation, « ce que je demande aux
   apprenants », « ce que je prévois pour l'évaluation ». Les **défauts naïfs restent IMPLICITES** (jamais
   étiquetés comme défauts). Rendu via le skill `markdown-to-styled-pdf` (weasyprint).
3. **Assembler l'archive à plat** : vidéos + PDF + DOCX + scénario PDF. Noms de fichiers **descriptifs**
   (pas les préfixes numérotés de la structure source).
4. 🔒 **ÉTAPE OBLIGATOIRE — Vérifier la cohérence sources ↔ scénario** (section suivante) **avant**
   de zipper/livrer. C'est l'étape qui rattrape les ressources « qui font tache » et les références
   pendantes.
5. **Zipper / déposer** (Filesender pour les fichiers lourds) ; l'habillage du lien sur Moodle est fait
   par le commanditaire côté plateforme.

## 🔒 Vérification de cohérence sources ↔ scénario (OBLIGATOIRE)

**Bidirectionnelle.** Lancer `scripts/check_archive_coherence.py <archive_dir> <scenario>` puis vérifier
manuellement les cas signalés :

1. **Références pendantes** — toute ressource **citée dans le scénario** doit exister dans l'archive
   (ex. le scénario parle d'une vidéo « retour séance » → elle doit y être, ou la mention doit partir).
2. **Ressources orphelines** — toute ressource de l'archive doit être **reliée au module** (citée/visible
   dans le scénario). Une ressource sans rapport avec le scénario « fait tache » → **la retirer**, et
   retirer aussi sa mention dans le scénario.
3. **Aucune mention d'un élément retiré** (vidéo supprimée, artefact généré exclu) ni du **contexte
   déporté** (public, « CIFOR », cahier des charges).
4. **Noms cohérents** entre scénario et archive ; pas de préfixes de structure obsolètes (`01_`, `02_`…).
5. **Totaux/durées cohérents** avec le manifeste.

> Règle d'or : **réécrire le scénario CONTRE l'archive finale**, jamais contre le cours d'origine —
> sinon le scénario cite des ressources absentes.

## Extension — du dossier de ressources au « package de mission »

Quand la mission est **individuelle et paramétrée** (ex. matrice *formations × sites*), le dossier remis à
chaque étudiant-freelance n'est plus seulement « ressources + scénario » : il devient un **package**.

1. **Contenu d'un package** (4 pièces) : le **cahier des charges** commun (PDF) · les **fiches personas**
du site (1 principale + 1 contrastée) · le **scénario naïf** (PDF) · le **dossier de ressources** (à plat ;
conserver les sous-dossiers si plusieurs intervenants).
2. **Nommage** `mission_<formation>_<site>` (dossier ET zip). Produire **dossier + zip**. Un zip par
mission ; au-delà de ~100 Mo → **Filesender**, pas de pièce jointe mail.
3. **Build reprenable** : marqueur `.done` par package, le script saute ce qui est fait (les gros volumes
font dépasser le timeout d'un run unique). Écrire les zips avec `arcname` relatif au dossier parent.
4. **Affectation** : si N étudiants = N combos, faire une **bijection** en carré latin (étudiant *k* →
formation `k mod F`, site `k div F`) — chaque combo utilisé une fois, pas deux voisins sur la même
formation. Livrer un **classeur d'affectation** (colonnes *Lien Filesender* + *Étudiant affecté* à
remplir) + un CSV prêt pour publipostage.
5. **Mail de mission** : template **HTML** (inline styles, table layout, `<meta charset="utf-8">` en tête —
sans lui weasyprint **et** certains clients rendent les accents en mojibake). Placeholders de publipostage
(`{{PRENOM}}`, `{{FORMATION}}`, `{{SITE}}`, `{{LIEN}}`, `{{VALIDITE_LIEN}}`…). Rendre un aperçu PNG
(weasyprint) et le **contrôler à l'œil** (accents, guillemets, placeholders résiduels) avant diffusion.
6. **Dépôt du livrable étudiant** : décrire la **forme attendue** dans le cahier des charges (ex. archive
de sauvegarde Moodle `.mbz` + espace Moodle individuel pour prototyper) — le format se **décrit**, il ne se
fournit pas.

> Le **cahier des charges** est un document de conception **commun** : y bannir toute référence à la SAé
> ou à l'existence d'autres missions (c'est un document de la simulation client), tout en gardant une
dimension **guidante**.

## Pièges

- **Un artefact généré se glisse dans le corpus et paraît du contenu.** Signature à connaître :
  l'accordéon de synthèse (les six sections canoniques de `brique-synthese-cours` :
  « Concepts clés / Synthèse détaillée / Liens avec d'autres notions / Points de
  vigilance / Résumé en 5 bullet points »), le podcast TTS, les flashcards.
  Avant de garder un `.md` « de contenu », vérifier s'il reproduit un template maison.
- **Le scénario naïf cite des ressources qui n'existent plus** (ex. la vidéo-régulation de 51 min
  supprimée du corpus). Réécrire le scénario contre l'archive finale (règle d'or ci-dessus).
- **Ressource hors module qui « fait tache »** : vidéo de retour sur l'évaluation d'un scénario Moodle
  précédent, compte-rendu de visio, etc. → la sortir de l'archive **et** retirer sa mention du scénario.
- **Le public/destinataire n'est pas dans l'archive** : il est déporté (cahier des charges). Ne jamais
  écrire « formateurs CIFOR » — c'est faux (CIFOR → INSPE).
- **Les `.md` bruts d'un nettoyage Moodle ne sont pas des ressources** : ~90 % sont des étiquettes/
  consignes → leur place est le scénario naïf, pas l'archive.
- **Vérifier le rendu PDF page par page** (skill `markdown-to-styled-pdf`) : en-tête de tableau vide,
  listes rendues en texte continu, titres orphelins.

## Scripts

- `scripts/check_archive_coherence.py <archive_dir> <scenario>` — contrôle bidirectionnel : fichiers de
  l'archive absents du scénario (orphelins) + mentions `*.mp4|*.pdf|*.docx` du scénario sans fichier
  correspondant (pendantes). Heuristique, à confirmer à la main. `scenario` = `.md` (texte direct) ou
  `.pdf` (texte extrait via pymupdf).
