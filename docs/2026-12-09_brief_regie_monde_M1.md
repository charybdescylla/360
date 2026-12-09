# Brief régie — intégration du monde M1 (09/12/2026)

Document autonome pour le développeur de la régie (web app Apps Script). Aucune autre source
n'est nécessaire pour le lire. Côté orchestrateur, tout est déjà implémenté et attend ce contrat.

## 1. Ce qui est demandé, en une phrase

Faire en sorte qu'un brouillon déposé sur la cible **`M1-ALL`** puisse porter **son propre
destinataire** (l'adresse d'un étudiant), au lieu de le dériver de la cible.

## 2. Pourquoi : les M1 n'ont pas d'alias

En M2, chaque campus a une adresse dérivable de la cible (`ip-<campus>-cifor.…`) : la régie peut
donc déduire les destinataires.

En M1, **ce n'est pas le cas**. Les étudiants n'ont aucun alias : ils écrivent depuis leur adresse
universitaire personnelle (`prenom.nom@etu.uca.fr`) et la réponse doit partir vers cette même
adresse. Un mail M1 a donc **un destinataire humain, unique, propre à chaque envoi** — il ne se
déduit d'aucune cible.

## 3. Ce qui fonctionne déjà (mesuré le 09/12, version r37)

| Attendu | État |
|---|---|
| `cible: "M1-ALL"` est accepté par l'action `brouillon` | ✅ |
| la régie écrit `monde: "M1"` sur l'événement et sur le fichier | ✅ (dérivé de la cible, rien à coder) |
| séparation des promotions M1 / M2 (un personnage M2 est refusé sur une cible M1) | ✅ |

## 4. Ce qui bloque (mesuré sur quatre dépôts de test)

Le paramètre `destinataires` de l'action `brouillon` est **ignoré** quand `cible = "M1-ALL"` :
le fichier produit porte `destinataires: []`.

Formes testées, toutes sans effet :

1. liste à une adresse individuelle → `[]`
2. liste à un alias interne connu → `[]`
3. liste à une adresse universitaire → `[]`
4. chaîne simple (`"adresse"`, au lieu d'une liste) → `[]`

Conséquence : la validation au pupitre produit un mail **sans destinataire**, donc inenvoyable.

## 5. Contrat demandé

### 5.1 `brouillon` avec `cible: "M1-ALL"`

- **Honorer `destinataires` tel que fourni** (une ou plusieurs adresses), **sans dérivation** depuis
  la cible, et l'écrire dans le fichier `pupitre/mails/…` comme aujourd'hui pour les campus.
- Si `destinataires` est **absent ou vide** → **renvoyer `ok: false` avec une erreur explicite**
  (« cible M1-ALL : destinataire requis »). Jamais un brouillon silencieusement sans To.
- Les champs `monde`, `type`, `canaux`, `auteur`, `titre`, `message` restent inchangés.

### 5.2 Pièce jointe (souhaité, pas bloquant au premier jet)

Un mail M1 porte souvent un document (étude de cas, ressource, zip). L'action `brouillon`
n'accepte aujourd'hui aucun fichier. Deux options acceptables :
- accepter un chemin de pièce jointe (le fichier étant déjà déposé dans le dépôt de travail) ;
- ou documenter explicitement que la pièce part par un canal séparé, et que la régie ne s'en
  occupe pas.

### 5.3 Actions d'extension (`reception`, `draft`, `document` — brief du 04/12)

Même règle pour la partie M1 : `to` = l'adresse de l'étudiant, `cible: "M1-ALL"` pour le
classement. Ne pas tenter de dériver un destinataire M1.

### 5.4 Personnages du monde M1

La séparation des promotions est en place ; il manque la voix émettrice côté M1. Aujourd'hui le
seul personnage M1 est « Siège CIFOR », qui émet depuis l'alias du service communication — ce n'est
pas la voix du circuit M1.

À créer dans l'onglet Personnages, rattachés à `M1-ALL` :
- « Pôle formateurs CIFOR » — boîte commune des formateurs (le « client » du circuit) ;
- « Xavier NICOLAS — IP senior » — l'ingénieur pédagogique senior du siège.

Chacun doit porter l'alias d'émission correspondant (le même que ceux utilisés par les mails déjà
envoyés depuis ce circuit : pôle formateur au dépôt, IP senior à l'envoi).

## 6. Ce qui ne change pas

- La boucle de validation au pupitre, `to_send/` → envoi → `mail_fait`.
- La suppression d'événement reste **humaine** (la clé Hermes n'a pas d'action de suppression).
- L'idempotence et les retries 502 : inchangés.

## 7. Vérification attendue après correctif

Un dépôt `brouillon` avec `cible: "M1-ALL"` et `destinataires: ["une.adresse@exemple.fr"]` doit
produire un fichier contenant :

```yaml
cible: "M1-ALL"
monde: "M1"
destinataires: ["une.adresse@exemple.fr"]
```

Et un dépôt **sans** `destinataires` doit échouer avec une erreur lisible.
