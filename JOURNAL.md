# Journal — Enterprise RAG

## Semaine 5 — Ingestion, LLM local et premier RAG (14 décembre 2026)

### Ce qui a été construit

- Lecture des PDF, DOCX et TXT ; OCR Tesseract (français) des pages de moins de 50 caractères
- Découpage page par page : 250 mots, 30 mots de chevauchement, métadonnées document + page
- Embeddings `intfloat/multilingual-e5-base` sur GPU, index FAISS exact (`IndexFlatIP`)
- LLM local `qwen3:8b` via Ollama, prompt avec citations `[document, p. X]` et phrase de refus fixe
- Script `ask.py` : réponse, extraits utilisés avec leur score, temps de recherche et de génération
- Scripts utilitaires : `make_sources.py` (génère `data/SOURCES.md`), `simulate_scan.py` (scans de test pour l'OCR)
- 9 tests automatisés (parsers + chunker)

### Corpus

Domaine : maintenance et sécurité industrielle (consignation, maintenance, risques machines,
convoyeurs à bande, retours d'expérience d'accidents). Détail et licences dans `data/SOURCES.md`.

| Indicateur | Valeur |
| --- | --- |
| Documents | 19 (INRS, Cramif, EU-OSHA, BARPI/ARIA, Suva, CCHST, CNESST, IRSST) |
| Pages avec texte | 586 |
| Pages passées par l'OCR | 49, dont 9 issues des 2 scans simulés (Suva, CCHST) |
| Chunks | 1 064 |

### Chiffres

| Indicateur | Valeur |
| --- | --- |
| LLM | qwen3:8b (Ollama, quantifié 4 bits) |
| Mémoire vidéo, modèle chargé | 5 535 Mio / 8 192 Mio |
| Vitesse de génération | 51 tokens/s (`eval rate`) |
| Indexation du corpus, GPU (RTX 3070 Ti Laptop) | 13,6 s |
| Indexation du corpus, CPU (i7-12700H) | 233,8 s, soit environ 17 fois plus lent |
| Temps de recherche | environ 300 ms (647 ms au premier appel) |
| Temps de génération | 1,3 à 1,4 s pour un refus, 2 à 4 s pour une réponse courte, 7 à 11 s pour une réponse longue |

### Les 10 questions de test

Questions : `data/eval/questions_semaine5.txt`. Sorties complètes : `reports/resultats_semaine5.txt`.
Toutes les citations ont été vérifiées dans les PDF.

| # | Type | Question | Réponse | Citations | Type d'échec |
| --- | --- | --- | --- | --- | --- |
| 1 | Claire | Étapes d'une consignation | Correcte (séparation, condamnation, dissipation, vérification) | Justes (ED 6109, p. 13) | — |
| 2 | Claire | Cause de l'incendie de la bande (coopérative agricole) | Correcte (rouleaux grippés, bande non auto-extinguible, tirage du capotage) | Justes (fiche ARIA 51594 et synthèse BARPI) | — |
| 3 | Claire | Angle rentrant : définition et danger | Correcte (écartement > 5 mm, angle < 90°, effet coin) | Justes (NT 68, p. 4) | — |
| 4 | Claire | Risque de décès : carrières / industrie manufacturière | **Fausse** : « trois fois » au lieu de 13 fois | Bon document, bonne page, extrait classé 1er | **Génération** : « 13 fois » est intact dans l'extrait fourni |
| 5 | Claire | Exigence de la CNESST après l'accident du convoyeur 1210 | Correcte (sécurisation de l'ensemble des convoyeurs) | Justes (p. 27) | Découpage : en-tête de page répété dans 4 extraits sur 5 |
| 6 | Plusieurs passages | Causes et prévention des incendies de bandes | Correcte et complète | Justes | Recherche peu diversifiée : 5 extraits du même document |
| 7 | Plusieurs passages | Précautions avant de débourrer ou nettoyer un convoyeur | **Partielle** (justes mais incomplètes) | Justes | **Recherche** : ED 6109 (consignation) non retrouvée |
| 8 | Page scannée | EPI près d'un convoyeur selon le CCHST | Correcte (casque, chaussures de protection) | Justes (page passée par l'OCR) | — |
| 9 | Sans réponse | Réglementation gabonaise sur la consignation | Refus correct | — | — |
| 10 | Sans réponse | Prix d'un convoyeur de 50 m | Refus correct | — | — |

**Bilan :**

- Sur les 8 questions qui ont une réponse dans le corpus : 6 réponses correctes, 1 partielle, 1 fausse.
- Sur les 2 questions sans réponse : 2 refus corrects, y compris le piège proche du domaine (Q9).
- Aucune citation inventée : toutes renvoient au bon document et à la bonne page.

### Observations, pistes pour la semaine 6

1. **En-têtes et pieds de page répétés** (rapport CNESST) : ils polluent les chunks. Les détecter et les retirer à l'ingestion.
2. **Vocabulaire différent entre question et documents** (Q7 : débourrer / nettoyer contre consignation / cadenassage) : tester la recherche hybride (BM25 + embeddings) et un reranker.
3. **Manque de diversité** (Q6) : les 5 extraits peuvent venir d'un seul document. Mesurer l'effet d'un top-k plus large, puis d'un reranking.
4. **Erreur de recopie d'un chiffre par le LLM** (Q4) : le bon extrait était fourni en premier, avec « 13 fois », mais la réponse dit « trois fois ». Prévoir des questions chiffrées dans le jeu d'évaluation et mesurer la fidélité de la réponse aux sources.
5. **Doublons entre documents** : la fiche ARIA 51594 est reprise dans la synthèse du BARPI. Le jeu d'évaluation doit accepter plusieurs sources justes pour une même question.
6. **Bruit de l'OCR** (Q7 : « où circuler » au lieu de « ou circuler ») : acceptable pour l'instant, à surveiller sur les questions portant sur des pages scannées.
7. **Piste pour le refus (semaine 7)** : le meilleur score vaut 0,843 (Q9) et 0,827 (Q10) pour les questions sans réponse, contre 0,856 à 0,886 pour les autres. Échantillon trop petit pour fixer un seuil.

### Problèmes rencontrés

- Fichiers `*:Zone.Identifier` créés par Windows lors de la copie vers WSL : ignorés par le parser, supprimés, ajoutés au `.gitignore`.
- `ModuleNotFoundError` : un fichier de test créé avant le module qu'il teste.
- Fautes de frappe dans les chemins (`sciprts`, `\` collé au milieu d'une ligne) : utiliser la touche Tab.
- Le site de BAnQ (documents de l'IRSST) était inaccessible : documents remplacés par le rapport d'enquête de la CNESST et le rapport R-442 de l'IRSST.
