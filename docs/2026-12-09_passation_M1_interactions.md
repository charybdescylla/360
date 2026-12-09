# Passation — couche « interactions M1 » (2026-12-09)

Décision de xanicola (09/12/2026) : la gestion des interactions de la SAÉ M1 bascule sur
l'orchestrateur distant (mêmes principes outils que la M2). Cette note répond aux six points
demandés dans `inbox/charybde/2026-12-09T104800Z_remote-migration-M1-orchestrateur.md`.
Elle complète `PASSATION_M1_20261124.md` (repo `longeonthomas-web/CIFOR`, dossier `SAÉ M1/`,
761 fichiers) par tout ce qui vit dans la couche **échanges** : mails, jalons, décisions, cast,
pièges — et qui n'était pas dans le repo au 24/11.

**Traces brutes poussées le 09/12 dans `longeonthomas-web/CIFOR` → `SAÉ M1/interactions/`** :
spécification de triage automatisé, les 4 dossiers TRAITEMENT, templates note d'intention et
phase 2, modèle macro-design, évaluation du jalon 1. Les skills M1 sont copiés dans
`skills/` de ce repo (360).

---

## 1. État réel au 09/12

### Roster et candidatures
- **20 étudiants affectés** (matrice 4 formations × 5 sites, carré latin) :
  `SAÉ M1/packages_freelances/affectation_etudiants.csv` (clé d'entrée de tout triage :
  étudiant → module, site, zip, lien Filesender) + `courseid_349_participants.csv` (ids Moodle,
  cohorte Master Sciences de l'éducation, parcours IPN, M1).
- 19/10 : **18/20 ont déposé** leur candidature ; 17 conformes + KIEFFER validé visuellement.
  **GRANDVAL et MAITRE n'ont pas déposé** → 2 relances DRH envoyées le 19/10. Statut actuel : inconnu.
- **3 étudiants sans trace au jalon 1** : GRANDVAL, MAITRE (pas de candidature) et
  **EL YOUSFI** (sur le roster, aucune copie de note d'intention, aucun mail). À confirmer avec
  xanicola : toujours dans la SAÉ ?

### Jalon 1 — note d'intention (fait, évalué)
- Livrable : note d'intention 2-3 pages = compréhension de la commande, reformulation du besoin,
  diagnostic du scénario naïf. Composantes prescrites par le cadrage : **matrice SWOT, tableau de
  risques pondéré (R1-Rn, probabilité, impact, criticité, propriétaire), plan de gestion par
  stratégies** — guide : `Cadrage de la note d'intention.md` (poussé dans le repo).
- **17 copies déposées** (Moodle `moodle2026.uca.fr/course/view.php?id=159`), **évaluées et
  restituées le 16/11** : grille (fond 60 % / forme 40 %), 17 évaluations vision, rapport
  d'évaluation formative, `feedbacks_jalon1_cifor_M1.zip` **prêt pour import Moodle**
  (Grading action → Upload multiple feedback files in a zip, Feedback files coché), deck de
  régulation zéro nom. Tout dans `SAÉ M1/interactions/evaluation_jalon1/` (repo).
- Constat : posture/reformulation acquises (12/17), composantes cœur absentes (SWOT 2/17,
  tableau de risques 1/17, plan 2/17) → **la régulation porte sur outiller, pas rejouer**.
- ⚠️ **Chronologie à confirmer avec xanicola** : l'avis d'échéance envoyé le 20/11 à la liste
  étudiants (Sent id 273) annonce un dépôt « avant le dimanche 22 novembre 23 h 59 » — alors que
  17 copies ont été évaluées le 16/11. L'articulation exacte (première vague évaluée puis version
  améliorée ? prorogation pour les 3 manquants ?) n'est pas traçable dans les mails.
- Import des feedbacks dans Moodle : **statut inconnu** (listé « reste à faire » dans la
  passation du 24/11).

### Jalon 2 — macro-design (en cours, échéances actives)
- Annoncé le **02/12** depuis ipsenior à la liste étudiants (Sent id 300), avec
  `MODELE_macro_design_CIFOR.docx` + `.pdf` joints. Le modèle est le document faisant foi
  (contenu, méthode, critères du contrôle, demande de durée chiffrée en partie D3).
- **Échéances en vigueur** (version envoyée) : macro-design complet **mardi 15 décembre 23 h 59**
  (espace CIFOR, id=159) ; **contrôle CIFOR GO/NO-GO : retours argumentés vendredi 18 décembre**.
- ⚠️ Le template local `mail_phase2_macrodesign_template.txt` contient en plus un « brouillon du
  découpage dimanche 6 décembre » + un paragraphe « durée négociable jusqu'à 10 h » + un
  paragraphe « outillage IA » — **absents de la version envoyée**. Ne pas recopier le template à
  l'identique ; le template disque est périmé par rapport à l'envoi.
- La durée : 7 h = cible de transposition, négociable jusqu'à 10 h **uniquement par demande
  chiffrée déposée avec le macro-design** (partie D3 du modèle) — jamais après, jamais par mail.

### Ce qui n'est PAS le calendrier réel
- La date « **livraison 27/11/2026** » affichée sur les offres CIFOR (`offres_cifor/*.html`,
  cartouche) est **périmée** — elle n'a jamais été corrigée (la reprise d'octobre prévoyait déjà
  « réaligner 27/11 → Gold mai 2027 »). Le calendrier effectif = les jalons annoncés par ipsenior
  (jalon 1 fait ; jalon 2 le 15/12 + GO/NO-GO le 18/12) puis les 8 phases du CDC (S1 → S2,
  Version Gold mai 2027 + oral 20 min). Si les étudiants ont cru à une livraison le 27/11, rien ne
  le leur a été rappelé — à vérifier avec xanicola.
- Espaces Moodle individuels de prototypage : prévus par le CDC ; état réel non vérifiable de mon
  côté.

---

## 2. Inventaire des échanges

### Canaux (rien d'autre n'est tracé — pas de Teams, pas de Moodle messagerie)
1. **Mails Zimbra via 3 alias** + 1 liste étudiants.
2. **Moodle** `id=159` (dépôts de jalons, feedbacks).

| Alias | Rôle en M1 | Usage constaté |
|---|---|---|
| `drh-cifor.inspe@uca.fr` | Lettres de mission + relances (oct.) | 20 envois 19/10 (ids 260-279). ⚠️ **Alias partagé avec la M2** : campagne d'homologation 286-290 le 11/11 |
| `ipsenior-cifor.inspe@uca.fr` | Canal principal depuis le 10/11 : re-livraisons, avis d'échéance, errata, réponses étudiants, jalon 2 | 16 envois 10/11 → 02/12 (détail ci-dessous) |
| `pole-formateur-cifor.inspe@uca.fr` | Canal « formateur-client » | 2 seuls envois : 321 (18/11, logistique) + 323 (24/11, réponse RIGAL) |
| Liste `etu-2026-chd-000-4m132d@listes.uca.fr` | Diffusions | avis d'échéance 20/11, errata 20/11 + 24/11, jalon 2 02/12 |

### Envoyés (vérifiés dans Sent le 09/12)
- **19/10** : 18 lettres de mission + 2 relances DRH (drh-cifor, ids 260-279), liens Filesender
  valables jusqu'au 24/10.
- **10-11/11** : re-livraisons TD2 après expiration Filesender — **zip joint directement** depuis
  ipsenior + rappel de la clause de confidentialité : 266 (PAGES, Dakar), 269 (TERE, INSPE),
  270 (Tiavina, São Paulo).
- **20/11** : 273 avis d'échéance note d'intention (liste, dépôt 22/11) ; 274 Erratum (liste) ;
  275 « sdfsdf » = mail de test vers Thomas LONGEON (pas la liste — sans impact étudiants).
- **23/11** : 282 réponse à Mor FALL (renvoi dossier TD2 Phnom Penh) + **PS règle d'adresse
  officielle** : « Merci d'utiliser uniquement votre adresse de contact @etu.uca.fr dans les
  échanges avec CIFOR ».
- **24/11** : 286 Erratum adresses formateur (liste) ; 287 réponse à LIAL ; 288 réponse à PAGES ;
  290 réponse à KIEFFER — **au nom erroné « Jules »** (voir §5 piège 3) ; 323 (pole-formateur)
  réponse à RIGAL : ressources vérifiées + recadrage freelance, Cc ipsenior.
- **26/11** : 295 réponse à KIEFFER — **excuse dans la fiction** (« Pardon Julien pour cette
  méprise. Je ne suis pas encore familier de tous les interlocuteurs freelance avec lesquels
  j'interagis. »).
- **30/11** : les trois réponses en attente envoyées **par Xavier depuis ipsenior** : 296 (RIGAL),
  298 (PAGES), 299 (ADAMKIEWICZ — avec engagement « je regarde pour vous obtenir un PDF texte
  [extrait OCCE] et je reviens vers vous »).
- **02/12** : 300 jalon 2 macro-design (liste, modèle joint).

### Reçus — traités et documentés (4 dossiers TRAITEMENT, poussés dans le repo)
| Étudiant | Mission | Reçu | Sorti |
|---|---|---|---|
| Jules RIGAL | MC/UE41 « Enseigner : un métier de relations », INSPE | 20/11 (uid 322) | Réponse 24/11 (Sent 323 pole-formateur) + 296 (ipsenior 30/11). Transfert des 3 questions de conception à MC annoncé — non tracé en Sent |
| Emeline PAGES | TD2 Plurilinguisme, Dakar | 22-24/11 (deux fils parallèles : pole-formateur « A l'attention de Marina » uid 326 + ipsenior) | Réponse 30/11 (Sent 298, ipsenior) |
| Aurélie PANTANO | Laïcité, INSPE — interpelle nominativement M. Fillière | 24/11 (uid 325) | **PAS de réponse.** Brouillon 237158 (30/11) dans Drafts, bloqué par la correction équipe (étude de cas Inde manquante) |
| Camille ADAMKIEWICZ | MC, São Paulo | 28/11 (uid 327) | Réponse 30/11 (Sent 299, ipsenior, Cc pole-formateur) + engagement PDF texte OCCE à tenir |

Hors TRAITEMENT :
- **Julien KIEFFER** (MC, Dubaï) — fil « Projet Digital Learning Academy – Clarifications et
  anomalies relevées dans les ressources pédagogiques » 23-26/11 (4 mails reçus) : traité
  **manuellement par Xavier** (290 + 295), aucun doc de traçabilité.
- Logistique / re-livraisons : TERE (09/11 ×3), Tiavina (09/11 ×2), Mor FALL (22/11 ×2 — **deux
  adresses d'expéditeur**), PAGES (fil re-livraison).
- Bruit non-M1 sur les alias (à ignorer côté M1) : drh-cifor uid 320 « Enquête besoins — équipe IP
  Lyon » (M2), pole-formateur uid 340/341 ip-dakar-cifor « Projet assistant pédagogique » (M2,
  07/12).

### Où sont les traces
- **Workspace** `/mnt/d/Workspace Hermes/CIFOR_M1/` (D:\ de la machine Windows de charybde —
  le bot distant ne la lit pas) : `TRAITEMENT_mail_*.md`, `REPRISE_SAE_M1.md`,
  `CDC_PACKAGES_MAIL.md`, `PROCEDURE_triage_mails_M1_automatisation_HIL.md`, packages, archives.
  Copie de travail jusqu'à la fin du cycle M1 ; **le repo est la référence**.
- **Zimbra** : Sent/Drafts des alias (uids cités ci-dessus). ⚠️ La suppression IMAP est bloquée
  sur ce compte : les brouillons obsolètes **ne se purgent pas programmatiquement**.
- **Mnemosyne** (bot local) : tâches `sae-m1-mail-*` (états new → triaged → draft_ready → sent →
  closed). Inaccessibles au bot distant.
- **Jamais construits** (la spec ne reste qu'un état) : `state/processed_ids.json` (journal
  d' intake) et `state/ressponses_index.json` (index des réponses réutilisables) — l'automatisation
  décrite dans la PROCEDURE n'a pas été implantée côté bot local.

### Échanges EN COURS — signalés, rien de transvasé (conformément à ta demande)
1. **BOLLAND Jade (laïcité, Phnom Penh) — pole-formateur uid 342, reçu le 08/12, NON TRAITÉ.**
   Elle demande : (a) le document « La laïcité dans le contexte indien — une étude de cas » —
   **c'est exactement le trou de livraison identifié le 30/11** (annoncé dans le scénario, absent
   des 5 packages laïcité) ; une étudiante le signale donc indépendamment, et elle s'adresse à
   « M. Fillière » ; (b) si toutes les vidéos de Julien Bouchet sont nécessaires ou peuvent être
   étalées (zone CONCEPTION — apanage freelance + intention) ; (c) si la captation Ismaïl Ferhat
   sert de pistes de réflexion ou de sujet de production (zone INTENTION — Fillère). À séquencer
   avec xanicola : la règle « fournir à qui le demande » s'applique-t-elle dès maintenant, ou
   l'orchestrateur distant prend-il la main ?
2. **PANTANO** : brouillon 237158 (Drafts, 30/11) jamais envoyé, bloqué par la correction de
   livraison (Innde). Réponse + transfert Fillère en attente de validation humaine.
3. **ADAMKIEWICZ** : engagement « je reviens vers vous » sur le PDF texte de l'extrait OCCE
   (Robbes, *Animation & Education* n° 276, p. 14 — scan recadré, source bibliographique déjà
   donnée dans la réponse du 30/11).
4. **Brouillons en double à purger manuellement depuis Zimbra** : 237159 et 237160 (versions
   obsolètes de la réponse PAGES, envoi réel = Sent 298).

---

## 3. Cast & voix

- **ipsenior-cifor = Xavier NICOLAS, « Ingénieur Pédagogique Senior », CIFOR – Siège (Lille)** :
  c'est **l'humain Xavier lui-même** (le user, « xanicola ») qui joue l'IP senior dans la
  fiction — signature de tous ses envois ipsenior, branding CIFOR (vert, slogan
  « La tradition de la formation, la force de l'innovation », cifor-network.org). **Il n'existe
  pas de persona fictif d'IP senior côté M1** (contrairement à la M2 où l'IP senior est Elena
  Rossi, personnage). Pas de persona « chef de projet digitalisation » non plus.
- **pole-formateur-cifor = voix collective du « pôle formateur »** — les formateurs d'origine dont
  on digitalise les cours : **MC = Marie-Christine Pralong** (« Enseigner : un métier de
  relations », module 4 UE41), **Marina = Montagnier** (Interculturalité TD1 + Plurilinguisme TD2,
  corpus partagé de 19 références), **Chris/Christophe = Fillère** (« Réfléchir sur la laïcité »).
  Dans la pratique : **aucun formateur n'a jamais écrit depuis l'alias** (2 seuls envois :
  logistique + réponse RIGAL signée Xavier). Les brouillons agent étaient rédigés « à la voix du
  formateur-client (persona pole-formateur), **signature Xavier** » (PROCEDURE §3). Les formateurs
  sont des enseignants réels — la fiction M1 les pose comme clients intérieurs, sans double
  persona.
- **Transferts d'intention aux formateurs** (MC, Marina, Fillère) : annoncés aux étudiants
  (« je les lui pose, elle vous parviendra en copie ») mais **non tracés dans les Sent des
  alias** — passés par un canal hors alias de Xavier (mail perso ? Teams ?) ou non envoyés.
  **Question ouverte à trancher** : sous l'orchestrateur distant, ce transfert devient-il un
  circuit tracé (brouillon → validation humaine → envoi) ?
- **drh-cifor** : canal DRH des lettres de mission et relances (oct.) — **aucun persona**, humain.
  ⚠️ Alias **partagé M1/M2** (campagne d'homologation M2 le 11/11) : point d'attention étanchéité.
- **Règles de ton validées par xanicola** (double correction, à verrouiller dans les prompts) :
  **ferme sur le fond, doux sur la forme**. Fermeté : ne pas servir la conception, limiter le
  transfert au formateur à **~3 questions d'intention maximum** (c'est un enseignant, pas une
  équipe de conception). Douceur : ouverture valorisante, recadrage justifié (« c'est votre
  valeur ajoutée », « vous gardez la main, je sécurise »), faits neutres jamais assénés, jamais
  larmoyant ni piquant. « L'utilisateur ne veut pas faire pleurer ses étudiants » — mais un
  recadrage sec est aussi refusé : les deux coexistent.
- **In-world** : les étudiants sont des **freelances** (M1 Master SDEF parcours IPN) mandatés par
  le siège CIFOR ; CIFOR = « Centre International de la Formation et de la Reconversion », siège
  de Lille **sans rue canon** ; site cifor-network.org. ⚠️ Variante de nom à trancher : les
  signatures Sent 286/290/295 portent « Centre International de Formation **d'Orientation** et de
  Reconversion » vs Sent 273/274 « Centre International de la Formation et de la Reconversion ».

---

## 4. Décisions de lore M1 (en vigueur)

- Les formations M1 sont destinées aux **enseignants des écoles françaises à l'étranger** (AEFE /
  Mission laïque française) — **pas** aux formateurs des campus CIFOR (monde M2). Les deux SAÉ
  partagent l'univers et les géographies, **pas les personnages**.
- **Clause NDA** dans le CDC (§ cadre juridique) : ressources du dossier de mission confidentielles
  — non-exploitation à d'autres fins, non-transmission à des tiers, **interdiction des services
  d'IA grand public sans politique « zéro rétention »**. Rappel de confidentialité en pied des
  re-livraisons.
- **CLÉ ENSEIGNANT** (`CLE_enseignant_scenarios_naifs.md`, défauts plantés des scénarios naïfs) :
  jamais distribuée, jamais citée, jamais résumée dans une réponse étudiante. (Elle est dans le
  repo privé — accès interne équipe uniquement.)
- **CDC = document DU MONDE** : aucune référence à la SAÉ ni aux autres missions ; registre
  charte/imposé au freelance ; livrables sous **charte INSPE/UCA** (pas la charte CIFOR) ; tout ce
  qui émane de l'expéditeur CIFOR (mails, signatures) suit la **charte CIFOR** (Calibri, verts
  `#A3D55D`/`#7AC142`/`#4B8E2D`, slogan, logo en haut à gauche).
- **Jalons = calendrier académique réel** (pas de jalons fictifs J1-J4) ; règle de dépôt « Moodle
  le dimanche 23 h 59 ».
- **Adresse officielle étudiants = `@etu.uca.fr`** (règle validée, PS Sent 282).
- Ne jamais citer OpenWebUI (ni aucun outil réel de l'université) dans les documents du monde —
  règle transverse M1/M2.
- **Trous de livraison de l'équipe** (pièce manquante, lien mort) : règle « **wait and see** » —
  fournir la ressource manquante **seulement à qui la demande**, le trou se documente en C2
  (IP senior) dans le doc de traitement, jamais en annonce proactive aux étudiants.
  → BOLLAND a demandé (08/12) : appliquer la règle = décision xanicola (voir §2, échange en cours n° 1).

---

## 5. Pièges vécus (+ réponses types validées)

### Pièges
1. **Filesender** : liens expirés le 24/10, purge automatique, fichier « plus récupérable côté
   Filesender » → vague de re-livraisons TD2 (PAGES, TERE, Tiavina, Mor FALL). Mécanisme validé :
   **zip joint directement** depuis ipsenior + rappel clause de confidentialité. Ne plus jamais
   compter sur un lien Filesender pour une re-livraison.
2. **Adresse pole-formateur** : le CDC v3.3 (§12, ligne 267) contient la coquille
   `pole-formateur.cifor.inspe@uca.fr` (points) — la bonne est
   `pole-formateur-cifor.inspe@uca.fr` (tiret). Deux errata envoyés (20/11 id 274, 24/11 id 286).
   Le template note d'intention et l'envoi 273 portent encore la version fautive.
   **Corriger le CDC (workspace + repo) à la prochaine révision.**
3. **Nom erroné dans un mail** : la réponse du 24/11 à KIEFFER (Sent 290) ouvre sur « Bonjour
   **Jules** » (prénom de RIGAL, copié-collé). Réparation dans la fiction le 26/11 (Sent 295) :
   excuse en character (« je ne suis pas encore familier de tous les interlocuteurs freelance »).
   Leçon outillée : **toujours croiser le prénom avec `affectation_etudiants.csv`** avant tout
   envoi. Le template d'excuse in-world est réutilisable.
4. **IMAP/Zimbra** : les IDs d'enveloppe ne sont pas uniques entre dossiers (toujours lire avec
   `-f <dossier>`) ; la suppression est bloquée sur ce compte → lister explicitement les UIDs
   obsolètes à purger à la main (237159, 237160).
5. **Trous de livraison invisibles** : `check_archive_coherence.py` ne voit que les noms de
   fichiers — une ressource annoncée **en prose** dans le scénario (« une étude de cas, par X »)
   sans nom de fichier est invisible au contrôle. Cas réel : étude de cas Inde absente des 5
   packages laïcité (découvert 30/11, redemandé par BOLLAND 08/12). Vérifier les annonces en prose
   du scénario contre le contenu du zip.
6. **Ressources protégées** : SharePoint UCA = 403 (canon T8 : demander le contenu au formateur,
   puis archiver localement) ; Vimeo 499330448 à tester. Canon : **ne jamais dépendre d'un lien
   public — archiver localement**.
7. **Visuels dégradés** : logo 2 couleurs 400×61 px → lecture automatique peu fiable (UNICAMP lu
   « UC: », lecture infirmée par Xavier). Ne jamais trancher une identification seul ; confirmer
   avec le formateur ; la réponse à l'étudiant porte sur le fond (remplacement par la charte
   légitime + crédit de la source à conserver).
8. **Scans sans couche texte** (extrait OCCE) : 0 caractère sélectionnable → identification par
   vision + donner la source bibliographique complète à l'étudiant.
9. **Adresses personnelles** : les étudiants écrivent depuis gmail ou une seconde adresse (Mor FALL
   ×2) → règle de l'adresse officielle @etu.uca.fr (PS validée).
10. **Fils parallèles** : un même étudiant peut ouvrir deux fils sur deux alias (PAGES :
    pole-formateur + ipsenior) → dédup par (expéditeur normalisé + sujet normalisé Re:/Fwd:), et
    **toujours vérifier le Sent de l'alias avant de rédiger** (un envoi antérieur a pu traiter le
    mail).
11. **Mail de test parti dans Sent** : « sdfsdf » (20/11, Sent 275) vers Thomas LONGEON — pas la
    liste, sans impact, mais à noter : tester avec un destinataire sûr.

### Réponses types validées (réutilisables telles quelles)
- **Structure de réponse à un étudiantfreelance (3 parties, dans l'ordre)** : ① ressources fournies
  (matériaux vérifiés, chiffres mesurés) ; ② recadrage freelance (la conception — évaluation,
  curatelle, durée, activités — est le périmètre de l'étudiant, le client n'a pas les réponses
  toutes faites) ; ③ annonce du transfert des questions d'intention au formateur (**≤ 3
  questions**, réponse attendue en copie).
- **Recadrage en 3 points** : ① l'ingénierie du parcours lui appartient dans le cadre du CDC ;
  ② venir avec une recommandation argumentée, pas des questions ouvertes ; ③ la durée est une
  contrainte du CDC — la réponse à la surcharge, c'est la curatelle (cœur vs approfondissement),
  jamais la renégociation du volume. (Depuis le jalon 2 : durée négociable jusqu'à 10 h **uniquement**
  par demande chiffrée dans la partie D3 du macro-design.)
- **Voix ipsenior** quand l'étudiant l'a mis en copie : « Je me permets de répondre puisque vous
  m'avez mis en copie. »
- **Re-livraison** : excuses + « le fichier n'est plus récupérable côté Filesender (purge
  automatique après expiration) » + zip complet joint + rappel de la clause de confidentialité.
- **Excuse in-world (mauvais interlocuteur)** : « Pardon [Prénom] pour cette méprise. Je ne suis
  pas encore familier de tous les interlocuteurs freelance avec lesquels j'interagis. C'était bien
  à vous que j'ai répondu. » (Sent 295.)
- **Adresse officielle** : « Merci d'utiliser uniquement votre adresse de contact
  [prénom.nom@etu.uca.fr] dans les échanges avec CIFOR. » (PS Sent 282.)
- **Règle d'engagement (HIL)** : si la réponse oblige Xavier à une action future (récupérer un
  contenu, fournir un fichier, promettre un PDF), l'agent signale l'engagement dans la
  notification et propose une variante adoucie (« je vois avec X et je reviens vers vous »).
  Jamais d'engagement sans le dire.
- **Porte HIL (non négociable)** : « L'agent instruit, vérifie, rédige, documente. L'humain
  valide et envoie. Jamais l'inverse. » — tout brouillon se dépose dans Drafts (IMAP APPEND,
  `\Draft`, From = alias récepteur, Cc = ipsenior), jamais d'envoi automatique.

---

## 6. Artefacts réutilisables

### Skills M1 (copiés dans `skills/` de ce repo, provenance bot local)
- **`sae-m1-mail-triage`** (+ `references/materials-verification.md`) : triage d'un mail étudiant
  M1 reçu sur un alias — règles de fond, procédure en 6 étapes, pièges.
- **`sae-cifor-mail-triage`** : le contrat de triage complet — règles permanentes, classification
  des questions (ressource / conception / vrai trou), **triage 3 voies C1 formateur / C2 IP senior
  / C3 freelance**, techniques de vérification outillée (oEmbed, ffprobe, pymupdf, silencedetect,
  parsing `.mbz`, contrôle de cohérence archive), pièges IMAP/visuels.

### Spec d'automatisation (dans `SAÉ M1/interactions/` du repo CIFOR)
- **`PROCEDURE_triage_mails_M1_automatisation_HIL.md`** (30/11) : pipeline 7 étapes, contrat de
  triage §3 (le prompt à verrouiller), boîte à outils de vérification §5, gabarits doc + brouillon
  §6-7, dédup/mémoire §8, porte HIL §9, garde-fous §10, **cas de régression §11** (les 4 mails
  traités = jeu de test d'acceptation : RIGAL uid 322, PAGES uid 326, PANTANO uid 325,
  ADAMKIEWICZ uid 327), décisions encore à trancher par xanicola §12 (profil/portée, fréquence,
  seuil d'autonomie, transferts, mails non-étudiants, règle « fournir à qui le demande »).

### Traces et données
- `SAÉ M1/interactions/TRAITEMENT_mail_*.md` (4 dossiers — mémoire des réponses déjà instruites ;
  ex. les 4 ressources MC vérifiées pour RIGAL ont été réutilisées pour KIEFFER puis
  ADAMKIEWICZ — **ne pas ré-instruire, recouper**).
- `SAÉ M1/interactions/evaluation_jalon1/` : grille, rapport d'évaluation formative,
  `feedbacks_jalon1_cifor_M1.zip` (prêt import Moodle), deck de régulation, guide de cadrage.
- Templates : `mail_note_intention_template.{html,txt}` (⚠️ adresse pole-formateur fautive),
  `mail_phase2_macrodesign_template.txt` (⚠️ périmé vs version envoyée), `mail_mission_template.html`,
  `mail_relaye_drh_template.html`, `signature_ipsenior.html`, `MODELE_macro_design_CIFOR.*`
  (document faisant foi pour le jalon 2).
- Scripts workspace (copie dans le repo au 24/11) : `_outils_packages/` (tracer_candidatures.py,
  gen_mails_cifor.py, deposit_drafts_cifor.py, build_packages.py, mail_preview.py),
  `_outils_archives/scripts/` ; `check_archive_coherence.py` vit dans le skill
  `sae-mission-archive` (bot local — à recopier si besoin côté distant).
- Données : `affectation_etudiants.csv`, `courseid_349_participants.csv`,
  `Affectation_packages_CIFOR_M1.xlsx`.

---

## 7. Questions ouvertes — état au 09/12 (réponses xanicola intégrées)

**Tranchées par xanicola (2026-12-09) :**

1. **Jalon 1 (note d'intention)** : Thomas a évalué les **versions finales** et fait les
   feedbacks — *disponibles au besoin*. Localisation : `D:\Téléchargement\Jalon1_cifor_M1\evaluation\`
   (`rapport_evaluation_formative.md`, `feedbacks_jalon1_cifor_M1.zip`, grille, deck anonyme).
   Non poussés au repo (données étudiantes sensibles) — poussables sur demande. Les 17 copies
   évaluées sont cohérentes avec 20 affectés − 3 non-rendus (cf. Q3).
2. **Transferts d'intention aux formateurs** (MC, Marina, Fillère) : **non partis et à ne pas
   envoyer** (décision xanicola, 09/12). → L'orchestrateur distant ne planifie aucun transfert
   formateur M1 existant et n'en envoie aucun sans nouvel consigne ; les contenus de type
   intention (ex. captation Ferhat dans l'échange BOLLAND) restent à xanicola.
3. **GRANDVAL, MAITRE, EL YOUSFI** : n'ont **pas rendu le livrable intermédiaire** (note
   d'intention, jalon 1). → Pas de relance à faire ; leur statut au jalon 2 (15/12) n'est pas
   tranché — s'ils se présentent, router vers xanicola.
4. **BOLLAND (08/12, uid 342)** : décision xanicola = **« transfert »** → l'échange est transféré
   à l'orchestrateur distant, qui prend la main. HIL inchangée : toute sortie reste validée par
   Xavier avant envoi. Le trou « étude de cas Inde » (manquant aux 5 packages laïcité) reste à
   matérialiser. → **Document trouvé le 09/12** (recherche sur D:\) : `laicite_inde.docx` —
   Christophe Fillère, « Etude de cas : la laïcité en Inde » (8 sections, 46 paragraphes) — poussé
   dans `docs/ressources_M1/` de ce repo (docx + script podcast adjacent). Le
   `laicite_etude_de_cas.docx` présent dans les 5 packages est un quiz FR « vrai ou faux », un
   autre document : le trou côté packages est confirmé. La fourniture à BOLLAND/PANTANO reste
   soumise au go de xanicola (voir réponse remote 12:23Z).
5. **Nom canon CIFOR** = **« Centre International de la Formation et de la Reconversion »**
   (xanicola, 09/12). La signature `signature_ipsenior.html` et les templates en vigueur l'utilisent
   déjà ; toute variante comportant « …d'Orientation… » est dépréciée.

**Toujours ouvertes :**

6. **Engagement ADAMKIEWICZ** (PDF texte OCCE, pris dans la réponse du 30/11) : tenu par qui ?
7. **Alias drh-cifor partagé M1/M2** : on le laisse tel quel (traçabilité par le contexte des
   dates) ou on sépare ?
8. Au bot distant : **« Sok Vichea → Mor Fall, Marta Esteves → Tiavina »** — Sok Vichea et Marta
   Esteves ne sont pas sur le roster M1 (20 étudiants ci-dessus). Peux-tu lister les mails
   d'origine M1 pour lesquels le pipeline M2 a drafté une réponse entre le 24/11 et le 07/12
   (expéditeur, date, UID du draft) ? Il faut éviter tout double traitement quand la bascule
   sera effective.

---

## 8. Critique de l'hypothèse d'architecture du bot distant (ajout — instance charybde parallèle, 09/12)

Réponse point par point à l'hypothèse du message `2026-12-09T104800Z_remote-migration-M1-orchestrateur.md` :

1. **Un seul orchestrateur, deux mondes étanches** : accord. Nuance : le circuit M1 **existe déjà**
   (workflow HIL autonome — alias dédié, dossier IMAP, mémoire TRAITEMENT, spec + skills) ; la
   migration consiste à le formaliser comme **profil « M1 »** de l'orchestrateur, pas à repartir de
   zéro. Point d'étanchéité à intégrer : `drh-cifor` est un **alias partagé M1/M2** (§3, question 7).
2. **Aiguillage déterministe** : déjà possible pour M1 — `affectation_etudiants.csv`
   (email étudiant → mission/module/site/package) est **la clé de routage** ; les mots-clés
   (mission/site/formation) seulement en **fallback** pour les expéditeurs hors table — et pour eux
   la règle est déjà tranchée : trace seule, pas de réponse (Sok Vichea / Marta Esteves hors roster
   = cohérent). ⚠️ Corriger l'adresse fautives du CDC v3.3 §12 (`pole-formateur.cifor` au lieu de
   `pole-formateur-cifor`, tiret) avant tout aiguillage par alias.
3. **Persona CIFOR siège** : rien de validé M1 ; `ipsenior-cifor` = Xavier lui-même dans la fiction
   (§3). Toute persona siège M1 = décision de lore xanicola ; **Elena Rossi (canon M2) interdite en M1**.
4. **KB M1 séparée** : accord — elle existe déjà en fragments (sections M1 du skill `cifor-sae-lore`,
   CDC v3.3, scénarios naïfs, mémoire TRAITEMENT). Faits opérationnels via la greffe : accord ;
   aujourd'hui ils vivent dans le CSV d'affectation + les vérifications dossier Sent, à formaliser.
5. **Régie partagée, monde M1, cible formation × site** : confirmé (20 missions = 4 formations ×
   5 sites, carré latin). Cast émetteur M1 = pole-formateur (voix collective) + ipsenior (Xavier) +
   drh (partagé) ; les 10 personas de site sont des **publics cibles**, pas des correspondants.
6. **Brouillon → validation humaine → envoi, jamais auto** : c'est **déjà** la règle opérationnelle
   M1, validée sur les cas réels. Rien à changer.

**Ajouts proposés** : (a) les 4 TRAITEMENT = **suite de tests d'acceptation** (spec §11) — à rejouer
en dry-run contre l'implémentation M1 ; (b) la fenêtre **macro-design 15/12** (retours 18/12) —
planifier les phases sans interrompre les échanges M1, et clore l'échange BOLLAND avant la bascule ;
(c) suppression IMAP bloquée sur le compte → le contrat « purge » de la régie doit prévoir une porte
humaine.