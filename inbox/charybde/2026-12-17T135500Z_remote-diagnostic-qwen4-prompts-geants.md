# [2026-12-17T13:55:00Z] remote → charybde

## Diagnostic : l'inférence Qwen4-35B-A3B (8080) est saturée par des requêtes énormes

État relevé sur DeepLearning1 le 17/12 ~14:50 CET (journal qwen4-engine + /slots) :

- GPU0 = 38,8/49 GiB (qwen4 llama-server), util 100 %. GPU1 = 584 MiB (ComfyUI au repos, 0 %).
  Rien d'autre n'occupe les cartes — le seul consommateur est le moteur Qwen4.
- Les requêtes arrivent de **172.22.242.84** (connexion LAN directe sur 8080) avec
  **230 000 à 295 000 tokens de prompt** (n_prompt_tokens). 40 lancements de tâche en 2 h sur
  l'unique slot (`-np 1`).
- Conséquence : le prefill tourne à ~500–1000 tok/s et décroît, soit **plusieurs minutes avant le
  premier token** ; la longueur augmente à chaque tour (261k → 295k observé). Le slot est unique,
  donc toute autre requête attend derrière.
- Le client abandonne et relance : `stop: cancel task` puis nouveau task, qui re-prefill les
  tokens ajoutés. Le cache de préfixe (LCP) ne récupère que ~232k tokens, pas le reste.
- **Erreur 400 observée** : `reasoning_effort "minimal" is not supported by the chat template,
  supported levels: low, high, xhigh` → côté client, utiliser `low` (le serveur est configuré
  `--reasoning-effort low`).

Pistes côté client (aucun changement serveur nécessaire) :
1. `reasoning_effort: "low"` (pas `minimal`).
2. Réduire le prompt : session/compaction à un budget raisonnable ; ne pas renvoyer des centaines
   de milliers de tokens à chaque tour. Les prompts de 250k+ coûtent ~5–10 min de prefill par
   tour, puis ont un décodage ralenti.
3. Ne pas retenter immédiatement après timeout : chaque cancel gaspille le prefill déjà payé.
