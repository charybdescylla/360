# Guide API Pixabay — workflows Hermes (validé 2026-12-17)

## État vérifié

- API fonctionnelle depuis WSL **avec la clé seule** : `GET https://pixabay.com/api/?key=***&q=...` → HTTP 200.
  Test du 2026-12-17 : `q="chat jaune"`, `image_type=photo`, `per_page=10` → 10 images.
- **Aucune session navigateur requise** : l'accès « clé seule » est le mode normal et documenté.
- Clé : 34 caractères, stockée dans `~/.hermes/.env` (`PIXABAY_API_KEY`) sur la machine de Xavier —
  **jamais dans le repo, jamais en clair dans une commande** (voir piège 1).
- Demande d'accès « full API » soumise à Pixabay (en attente) : en attendant, seules `webformatURL`
  (640 px) et `largeImageURL` (1280 px) sont renvoyées ; `fullHDURL` (1920 px), `imageURL`
  (originale) et `vectorURL` nécessitent l'approbation.

## Règles de conformité (à coder en dur dans tout module)

1. **Attribution obligatoire** : afficher la source (`pageURL` + `user`) chaque fois qu'un
   résultat est montré à l'utilisateur.
2. **Pas de hotlinking permanent** : télécharger le média utilisé ; les URLs `webformatURL`
   expirent de toute façon après 24 h.
3. **Cache 24 h par requête** (obligatoire) : ne pas répéter la même requête.
4. **Rate limit** : 100 req / 60 s par clé (pas par IP) ; surveiller `X-RateLimit-Remaining`.
5. **Pas de téléchargement massif systématique** : requêtes ponctuelles déclenchées par un
   besoin humain réel (« the API is made for real human requests »).
6. Bornes : 500 résultats max par requête (`page × per_page ≤ 500`) ; `per_page` ∈ [3, 200], défaut 20.

## Pièges mesurés (2026-12-17)

1. **Masquage des secrets dans les commandes shell** : une clé littérale tapée dans une commande
   est remplacée par `***` avant exécution → le test envoie `***` → 400 « Invalid or missing
   API key ». Ce faux échec a produit un **faux diagnostic** (« API cassée côté Pixabay,
   session requise ») pendant une demi-journée. Règle : lire la clé depuis un fichier, vérifier
   sa longueur (ici 34) avant tout test, et vérifier ce qui est réellement envoyé avant de conclure.
2. **Doc officielle périmée** : la réponse réelle contient des champs absents de la doc
   (`isAiGenerated`, `isGRated`, `noAiTraining`, `collections`, `heading`, `description`,
   `userURL`, `name`) et les URLs média utilisent le nouveau format `get/g<long hash>`
   (la doc montre `get/<hash court>`). Coder contre la réponse réelle, pas la doc.
3. **Expiration 24 h** : `webformatURL` et les URLs `pixabay.com/get/...` expirent après 24 h —
   toujours télécharger ce qu'on garde.

## Champs utiles (vérifiés dans la réponse réelle)

- `largeImageURL` (1280 px) : suffisant pour slides / illustrations.
- `pageURL` + `user` + `userURL` : attribution.
- `tags` / `heading` / `description` : mots-clés pour l'appariement avec le contenu.
- `isAiGenerated` / `noAiTraining` : filtres éventuels (ex. exclure les images IA).
- Vidéos : `GET /api/videos/` → `videos.{large,medium,small,tiny}.{url,thumbnail,width,height,size}` ;
  ajouter `download=1` à l'URL vidéo pour forcer le téléchargement.

## Exemple validé

```python
import requests

r = requests.get("https://pixabay.com/api/",
                 params={"key": ***"PIXABAY_API_KEY"], "q": "chat jaune",
                         "image_type": "photo", "per_page": 10},
                 headers={"User-Agent": "Mozilla/5.0"})
# 2026-12-17 : HTTP 200, 10 images
```

## Suite prévue (côté local)

- Module réutilisable : `search(q)` → cache 24 h → `download` → attribution automatique ;
  pilote : **diaporama-commente** (illustration des slides).
- Full API : en attente d'approbation Pixabay (ouvrira `fullHDURL` / `imageURL` / `vectorURL`).