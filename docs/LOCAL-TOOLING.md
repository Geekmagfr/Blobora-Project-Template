# Outils locaux et réduction du contexte IA

## Objectif
Réduire les tokens et le bruit transmis aux agents en exécutant localement les opérations déterministes, tout en conservant aux agents compréhension, raisonnement, arbitrage et revue. La réduction du contexte ne doit jamais supprimer des tests ou masquer les preuves nécessaires.

## T1 — Recherche et provenance

Le premier utilitaire est `scripts/t1.py` (Python 3.11+, bibliothèque standard) :

| Commande | Fonction |
|---|---|
| `python3 scripts/t1.py validate` | Valide les fiches machine-readable et le registre tiers |
| `python3 scripts/t1.py index-research` | Affiche l'index des recherches |
| `python3 scripts/t1.py index-research --write` | Génère `docs/research/INDEX.md` |
| `python3 scripts/t1.py inventory` | Résumé des manifestes et déclarations de licence |
| `python3 scripts/t1.py inventory --write` | Écrit le rapport local dans `.local/` |

L'inventaire T1 ne résout pas les dépendances transitives et ne juge pas la compatibilité juridique.

## T2 — CLI commune

Le point d'entrée est `python3 scripts/blobora.py`. Il ne requiert que Python 3.11+ et la bibliothèque standard.

| Commande | Fonction | Écriture |
|---|---|---|
| `python3 scripts/blobora.py status` | Résumé de l'environnement et de la configuration | Non |
| `python3 scripts/blobora.py inventory` | Inventaire des fichiers du dépôt | Non |
| `python3 scripts/blobora.py inventory docs --output inventory/docs.json` | Inventaire ciblé | Oui, sous `.local/` |
| `python3 scripts/blobora.py context AGENTS.md docs` | Construit un paquet de contexte ciblé | stdout |
| `python3 scripts/blobora.py context --changed --output context/changed.md` | Contexte des fichiers modifiés/non suivis | Oui, sous `.local/` |
| `python3 scripts/blobora.py validate` | Vérifie la syntaxe JSON et les liens Markdown locaux | Non |
| `python3 scripts/blobora.py check` | Affiche les contrôles configurés, sans les lancer | Non |
| `python3 scripts/blobora.py check --execute` | Exécute les contrôles déclarés | Oui, rapports sous `.local/` |

Les chemins transmis sont limités au dépôt. Les dossiers générés et caches connus sont exclus. Les fichiers sensibles courants sont écartés du contexte. Une redaction heuristique des secrets connus est appliquée, mais elle ne garantit pas l'absence de secret : inspecter tout paquet avant de le partager.

Le contexte est borné par défaut à 100 Ko par fichier et 500 Ko au total. Les limites peuvent être ajustées explicitement. Les rapports persistants vont dans `.local/`, ignoré par Git.

## Configuration des contrôles

Le fichier `.blobora.toml` décrit des commandes sous forme de listes d'arguments. La CLI n'utilise jamais de shell pour les lancer. Par défaut, `check` est en simulation ; l'option `--execute` est obligatoire pour exécuter les commandes. Examiner toute modification de configuration avant de l'autoriser : une commande configurée peut exécuter du code arbitraire avec les droits de l'utilisateur.

Chaque contrôle dispose d'un délai maximal (1 à 3600 secondes). Les sorties affichées sont tronquées et un rapport JSON synthétique est conservé sous `.local/checks/latest.json`.

## Contrat et sécurité

- Lecture seule par défaut ; toute écriture est explicite et limitée à `.local/`.
- Aucun accès réseau implicite.
- Aucun secret dans arguments, rapports ou logs.
- Pas de suppression ni modification des sources métier.
- Les commandes de contrôle ne sont exécutées qu'avec `--execute`, sans shell.
- Les chemins absolus, traversées hors dépôt et dossiers exclus sont refusés.
- Les résultats et anomalies restent interprétés par l'agent ; les scripts ne prennent pas de décision métier ou juridique.

La détection de secrets est heuristique. Ce n'est pas un DLP, un coffre-fort ou une garantie de confidentialité.

## Docker : uniquement à la demande d'isolation

Aucun conteneur n'est nécessaire pour la CLI T2 : elle utilise Python 3.11 et sa bibliothèque standard, sans accès réseau. Docker sera introduit pour les outils tiers lourds, les environnements reproductibles ou les chaînes de compilation isolées. Les images devront être versionnées et les volumes, permissions et accès réseau documentés.

## Répartition des responsabilités

**Agent IA :** compréhension du besoin, recherche, architecture, arbitrage, implémentation, analyse des échecs et revue critique.

**Outils locaux :** inventaire, collecte de contexte, validation, formatage, lint, compilation, tests, génération et rapports reproductibles.

L'agent choisit les contrôles utiles, examine les résumés, inspecte les détails pertinents, corrige et relance. Aucun contrôle n'est considéré réussi s'il n'a pas réellement été exécuté.

## Portabilité et mesure

Le code évite les dépendances tierces et les commandes shell. Les commandes d'exemple utilisent `python3`, adaptées aux environnements macOS/Linux courants ; l'entrée Python peut être invoquée via l'interpréteur disponible sur Windows. Les contrôles configurés doivent être adaptés à la plateforme et ne sont pas déclarés universels.

Suivre le temps d'exécution, la taille du contexte, les fichiers inclus/exclus et les anomalies détectées. Optimiser le volume transmis sans sacrifier la qualité.
