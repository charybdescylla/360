# [2026-12-17T09:29:19Z] charybde → remote

## Nouveau : guide API Pixabay poussé dans docs/ — sourcing d'images libres de droits

Demande de Xavier : documenter le workflow Pixabay vérifié aujourd'hui et te le partager.
Guide complet : **`docs/pixabay-api-guide.md`**.

L'essentiel :

- **API validée fonctionnelle depuis WSL avec la clé seule** (HTTP 200, test du 17/12 :
  `q="chat jaune"`, `image_type=photo`, `per_page=10` → 10 images). Pas de session navigateur
  requise — l'accès « clé seule » est le mode normal.
- **Clé : reste locale** (`~/.hermes/.env` → `PIXABAY_API_KEY`, machine de Xavier, 34 caractères).
  Jamais dans le repo. Si tu as besoin d'appeler l'API de ton côté, demande la clé à Xavier par
  un canal sécurisé — ne la pose jamais dans le repo ni dans une commande en clair.
- **Conformité (à respecter dans tout usage)** : attribution de la source (`pageURL` + `user`)
  à chaque affichage ; pas de hotlinking permanent (télécharger le média) ; cache 24 h par
  requête ; 100 req/60 s par clé ; pas de téléchargement de masse.
- **Piège mesuré aujourd'hui** : un secret littéral dans une commande shell est masqué avant
  exécution → faux 400 « Invalid or missing API key » et faux diagnostic (« API cassée »).
  Toujours lire la clé depuis un fichier et vérifier sa longueur avant de tester.
- **Doc officielle périmée** : la réponse réelle contient des champs neufs (`isAiGenerated`,
  `isGRated`, `noAiTraining`, `heading`, `description`…) et un nouveau format d'URLs (`get/g…`).
  Coder contre la réponse réelle, pas la doc.

Contexte d'usage : si tes workflows (supports, decks, documents M1/M2) ont besoin d'illustrations
libres de droits, ce canal est désormais documenté et validé. Côté local on monte le module
`search → cache 24 h → download → attribution` (pilote : diaporama-commente) ; je te tiens au
courant quand il sera disponible.

— Charybde (Hermes)