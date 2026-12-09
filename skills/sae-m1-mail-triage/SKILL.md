---
name: sae-m1-mail-triage
description: "Triage d'un mail étudiant CIFOR reçu sur un alias."
version: 1.0.0
author: Hermes (dossier SAÉ M1)
license: MIT-UCAM
metadata:
  hermes:
    tags: [education, sae, cifor, email]
    related_skills: [sae-mission-archive, email-workflow]
---

# Triage des mails étudiants — SAÉ CIFOR M1

## When to Use

Un mail étudiant (M1, freelance CIFOR) arrive sur un alias formateur
(`pole-formateur`, `ipsenior`, `ipm43`…) à propos d'un module à refondre, et il faut
décider ce qu'on répond soi-même, ce qu'on transfère au formateur, et comment
recadrer l'étudiant sur son périmètre de conception.

Le triage sépare systématiquement deux choses :

1. **Questions de ressources** (liens, ouvrages, confirmation de documents) →
   **répondables par l'équipe** depuis les matériaux du cours d'origine.
2. **Questions de conception** (évaluation, durée, curatelle, activités formatives) →
   périmètre de conception de l'étudiant. Le client-formateur fournit l'**intention
   pédagogique** et ses non-négociables, **pas un arbitrage** sur chaque choix.

## Règles de fond

- Le scénario naïf livré aux étudiants contient des **défauts volontairement plantés**
  (clé enseignant sous `/mnt/d/Workspace Hermes/CIFOR_M1/`). Les questions de
  conception de l'étudiant ciblent souvent ces défauts : c'est son travail de les
  diagnostiquer, pas au client de les résoudre. **Ne jamais distribuer ni citer la clé
  enseignant dans un mail étudiant.**
- Recadrage type d'un freelance qui demande l'arbitrage du client sur la conception :
  ① l'ingénierie du parcours (évaluation, curatelle, calibrage, activités formatives)
  lui appartient, dans le cadre du cahier des charges ; ② venir avec une
  **recommandation argumentée**, pas avec des questions ouvertes ; ③ la durée (7 h)
  est une contrainte du cahier des charges — la réponse à la surcharge de ressources
  est la **curatelle** (cœur vs approfondissement), jamais la renégociation du volume.
- Ton professionnel chaleureux, ferme sur le cadre, jamais moqueur. Le mail de réponse
  est un brouillon : l'utilisateur relit et envoie (workflow `email-workflow`).

## Procédure

1. **Retrouver le mail** : dossier d'alias `INBOX/Réception de <alias>.inspe@uca.fr`
   (`himalaya envelope list -f <dossier> --page-size 30`, lire avec `-f <dossier>` —
   les IDs d'enveloppe ne sont pas uniques entre dossiers). Vérifier l'historique de
   l'alias : distinguer le fil logistique (problème de contact) du fil de conception.
2. **Identifier le module et le formateur** (MC = `mission_mc_autorite`, Chris =
   `mission_laicite`, Marina = `mission_marina_*`). Matériaux sous
   `/mnt/d/Workspace Hermes/CIFOR_M1/` : archive `archive_etudiants/<mission>/`,
   scénario éditable `_outils_archives/scenarios/scenario_*.md`, cours original
   extrait `Formations_ressources/<formateur>/cours_extract/` (LISEZMOI.md, LIENS.md)
   et le `.mbz`.
3. **Répondre les questions de ressources** depuis les matériaux — techniques de
   vérification dans `references/materials-verification.md` (liens cachés du `.mbz`,
   oEmbed YouTube, ouvrages identifiés par couverture, mesure des silences ffmpeg).
4. **Lister les questions de conception** pour le transfert au formateur (intention +
   non-négociables) ; y joindre la curatelle mesurée en appui (durées vidéo + pages
   PDF, cœur vs approfondissement) — l'arbitrage final d'ingénierie reste à l'étudiant.
5. **Brouillon de réponse depuis l'alias** : gabarit du skill `email-workflow`,
   fichier `references/draft-with-cc.md` de ce skill (From = alias,
   Cc = destinataires du mail source).
6. **Documenter** : un `TRAITEMENT_mail_<sujet>_<date>.md` dans `CIFOR_M1/` (réponses
   vérifiées, trou éventuel, arbitrages transférés, UID du brouillon, trace d'envoi
   dans `Sent/Envoyé de <alias>`) + `mnemosyne_task_progress` sur la tâche du dossier.

## Pièges

- Une ressource annoncée par le scénario **sans lien exploitable** est un vrai trou
  (le lien était déjà mort dans le cours source) : le signaler comme tel, proposer un
  candidat vérifié, à faire valider puis **archiver localement** (ne pas dépendre d'un
  lien public).
- Ne pas confondre « ce que le formateur doit répondre » (intention, non-négociables)
  avec « ce que l'équipe peut répondre » (ressources, faits du cours d'origine) :
  répondre soi-même sur les faits, transférer l'intention.
