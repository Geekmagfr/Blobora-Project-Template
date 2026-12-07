# Architecture et développement

## Architecture générale

Le template est indépendant des langages, frameworks et fournisseurs d'agents. Son contrat commun est `AGENTS.md`. Les adaptateurs propres aux agents restent minces et renvoient vers le contrat commun et, si présent, `docs/PROJECT-PROFILE.md`.

## Outils locaux

- `scripts/t1.py` : recherche, provenance et inventaire initial
- `scripts/blobora.py` : CLI commune, sélection de contexte, validations et contrôles
- `scripts/hub.py` : prévisualisation et build du Project Hub
- `scripts/profiles.py` : catalogue des profils et initialisation des projets

Le noyau T1/T2/T5 repose sur Python 3.11+ et sa bibliothèque standard. MkDocs est une dépendance facultative réservée au Project Hub.

## Profils

Le catalogue machine-readable est `profiles/catalog.json`. Chaque profil Markdown ajoute des questions, exigences de conception, vérifications et livrables adaptés à un domaine. Les profils peuvent être cumulés.

`python3 scripts/blobora.py project init` génère `.blobora-project.json` et `docs/PROJECT-PROFILE.md`. Le générateur refuse les écrasements sans `--force` et ne modifie aucun fichier de code.

## Adaptateurs d'agents

Claude Code, ChatGPT, Copilot et les agents compatibles AGENTS.md utilisent des points d'entrée spécifiques mais partagent le même contrat. La convention est documentée dans `docs/AGENT-ADAPTERS.md`.

## Tests et qualité

Les tests unitaires sont dans `tests/`. La CI compile les outils, exécute les tests, valide le catalogue et les métadonnées générées, puis contrôle et construit les deux variantes du Project Hub.

Mettre à jour cette page dans la même tâche que les changements architecturaux significatifs.


## Personnalisation du Project Hub

Le projet peut personnaliser le thème, les styles, les composants visuels et le ton de sa vitrine. La documentation technique reste formelle. Voir `docs/HUB-STYLE-AND-EDITORIAL.md` dans le dépôt.
