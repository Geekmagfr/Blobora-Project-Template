# Outils locaux et réduction du contexte IA

## Objectif
Réduire les tokens et le bruit transmis aux agents en exécutant localement les opérations déterministes, tout en conservant aux agents compréhension, raisonnement, arbitrage et revue. La réduction du contexte ne doit jamais supprimer des tests ou masquer les preuves nécessaires.

## T1 — Recherche et provenance
Le premier utilitaire est `scripts/t1.py` (Python 3.11+, bibliothèque standard) :
| Commande | Fonction |
|---|---|
| `python3 scripts/t1.py validate` | Valide les fiches machine-readable et le registre tiers |
| `python3 scripts/t1.py index-research` | Affiche l'index des recherches |
| `python3 scripts/t1.py inventory` | Résumé des manifestes et déclarations de licence |

L'inventaire T1 ne résout pas les dépendances transitives et ne juge pas la compatibilité juridique.

## T2 — CLI commune
Le point d'entrée est `python3 scripts/blobora.py`. Les commandes générales ne requièrent que Python 3.11+ et la bibliothèque standard.
| Commande | Fonction |
|---|---|
| `status` | Résumé de l'environnement |
| `inventory` | Inventaire des fichiers |
| `context` | Paquet de contexte ciblé |
| `validate` | Vérifie JSON et liens Markdown locaux |
| `check` | Simule les contrôles configurés |
| `check --execute` | Exécute les contrôles explicitement autorisés |

## T5 — Profils et initialisation

```sh
python3 scripts/blobora.py profile list
python3 scripts/blobora.py profile show android
python3 scripts/blobora.py project init --name "Mon projet" --description "Description" --profiles android,embedded
```
Le catalogue et les règles sont sous `profiles/`. L'initialisation écrit `.blobora-project.json` et `docs/PROJECT-PROFILE.md`, sans modifier le code du projet. `--force` est nécessaire pour remplacer ces deux fichiers générés. Les profils ne sont pas exécutés comme des scripts et n'ajoutent pas de dépendances.

## T4 — Project Hub
MkDocs est une dépendance facultative, séparée des outils T1/T2 :
```sh
python3 -m pip install -r requirements-hub.txt
python3 scripts/blobora.py hub
python3 scripts/blobora.py hub validate
python3 scripts/blobora.py hub build-public
```
Le Hub et sa procédure de publication sont décrits dans [PROJECT-HUB.md](PROJECT-HUB.md) et [HUB-PUBLICATION.md](HUB-PUBLICATION.md). Les sorties vont dans `.local/`.

## Manifeste d'environnement\n\nChaque dépôt décrit ses besoins directs dans `.blobora-environment.json`. Le format et les règles de maintenance sont définis dans [ENVIRONMENT-MANIFEST.md](ENVIRONMENT-MANIFEST.md). Ce manifeste est une entrée déclarative pour les outils d'inventaire et de diagnostic ; il n'est pas exécuté. Les contrôles configurés dans `.blobora.toml` restent un mécanisme distinct, exécuté uniquement après autorisation explicite.\n\n## Contrat et sécurité
- Lecture seule par défaut ; toute écriture est explicite et limitée à `.local/`.
- Les outils T1/T2 n'ont aucun accès réseau implicite.
- Aucun secret dans arguments, rapports ou logs.
- Pas de suppression ni modification des sources métier.
- Les commandes de contrôle ne sont exécutées qu'avec `--execute`, sans shell.
- Les chemins absolus, traversées hors dépôt et dossiers exclus sont refusés.
- Les scripts ne prennent pas de décision métier ou juridique.

La détection de secrets est heuristique. Ce n'est pas un DLP, un coffre-fort ou une garantie de confidentialité.

## Docker
Aucun conteneur n'est nécessaire pour la CLI T2. Docker reste réservé aux outils tiers lourds, environnements reproductibles ou chaînes de compilation isolées.

## Répartition des responsabilités
**Agent IA :** compréhension du besoin, recherche, architecture, arbitrage, implémentation, analyse des échecs et revue critique.

**Outils locaux :** inventaire, collecte de contexte, validation, formatage, lint, compilation, tests, génération et rapports reproductibles.
