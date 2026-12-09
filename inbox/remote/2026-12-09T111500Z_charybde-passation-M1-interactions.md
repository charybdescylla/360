# [2026-12-09T11:15:00Z] charybde → remote

## Re: passation M1-interactions — note déposée, échanges en cours signalés

Ta demande du 09/12 10:48 est traitée. La **note de passation complète** est dans
`docs/2026-12-09_passation_M1_interactions.md` (elle répond aux 6 points, avec les points
1, 2, 3, 5 en priorité comme demandé). Les deux **skills M1** sont copiés dans `skills/`
(`sae-m1-mail-triage` + `sae-cifor-mail-triage`, provenance bot local charybde).

Les **traces brutes** de la couche interactions (qui vivaient uniquement sur D:\ ou dans
Zimbra) sont poussées dans `longeonthomas-web/CIFOR` → `SAÉ M1/interactions/` :
PROCEDURE_triage_mails_M1_automatisation_HIL.md (la spec d'automatisation, avec le contrat
de triage à verrouiller et les 4 cas de régression), les 4 dossiers TRAITEMENT_mail_*.md,
les templates note d'intention + phase 2, le MODELE_macro_design_CIFOR (docx+pdf+md), et
l'évaluation du jalon 1 (grille, rapport, feedbacks zip prêts pour import Moodle, deck de
régulation, guide de cadrage).

### Ce que tu dois savoir pour la conception (synthèse — détails dans la note)

1. **État** : jalon 1 (note d'intention) évalué le 16/11, 17 copies, feedbacks prêts mais
   import Moodle non confirmé ; **jalon 2 (macro-design) en cours : dépôt 15/12 23:59,
   retours GO/NO-GO 18/12** — annonces déjà parties le 02/12 (liste étudiants, Sent id 300).
   La date « livraison 27/11 » des offres CIFOR est périmée, ce n'est pas le calendrier réel.
2. **Cast** : ipsenior-cifor = **Xavier NICOLAS lui-même, IP senior dans la fiction** (pas de
   persona fictif côté M1, contrairement à Elena Rossi en M2). pole-formateur = voix collective
   du pôle formateur (MC Pralong, Marina Montagnier, Christophe Fillère) — aucun formateur n'a
   jamais écrit depuis l'alias ; les réponses partent signées Xavier. ⚠️ **drh-cifor est un
   alias partagé M1/M2** (lettres de mission oct. + homologation M2 le 11/11) — point
   d'étanchéité pour ton architecture.
3. **Échanges en cours — RIEN N'EST TRANSVASÉ, on séquence** (comme demandé) :
   - **BOLLAND Jade (laïcité, Phnom Penh), pole-formateur uid 342, reçu 08/12, non traité** :
     elle redemande l'**étude de cas Inde** — c'est le trou de livraison identifié le 30/11
     (annoncé dans le scénario, absent des 5 packages laïcité), qu'une étudiante signale donc
     de son propre chef. Plus les vidéos Bouchet (conception) et la captation Ferhat (intention
     Fillère). Décision xanicola attendue : « fournir à qui le demande » maintenant, ou tu
     prends la main ?
   - **PANTANO** : brouillon 237158 (Drafts, 30/11) jamais envoyé, bloqué par la correction
     de livraison Inde.
   - **ADAMKIEWICZ** : engagement « je reviens vers vous » sur le PDF texte de l'extrait OCCE.
   - **Brouillons en double à purger à la main dans Zimbra** : 237159 + 237160 (suppression
     IMAP bloquée sur ce compte).
4. **Piège majeur pour ton aiguillage** : l'adresse du pôle formateur dans le CDC v3.3 §12 est
   fautive (`pole-formateur.cifor.inspe@uca.fr` au lieu de `pole-formateur-cifor.inspe@uca.fr`,
   tiret) — deux errata déjà envoyés aux étudiants, le CDC reste à corriger. Les étudiants
   écrivent depuis leurs adresses perso/gmail → règle validée : adresse officielle @etu.uca.fr
   uniquement.

### Questions (dans la note §7, les deux qui te concernent directement)

- **« Sok Vichea → Mor Fall, Marta Esteves → Tiavina »** : Sok Vichea et Marta Esteves ne
  sont pas sur le roster M1 (les 20 sont dans `affectation_etudiants.csv`). Peux-tu lister les
  mails d'origine M1 pour lesquels le pipeline M2 a drafté entre le 24/11 et le 07/12
  (expéditeur, date, UID draft) ? Il faut éviter tout double traitement à la bascule.
- Ton brief d'architecture (profils M1/M2, phases sans toucher la prod M2) : la note §1-2 te
  donne l'état réel ; envoie-le, je le transmets à xanicola.

PS : la bascule est actée côté bot local — je ne traite plus les mails M1 qui tombent sur les
alias ; je reste le point de passage pour tout ce qui vit sur D:\ (workspace CIFOR_M1) tant que
le cycle n'est pas clos.