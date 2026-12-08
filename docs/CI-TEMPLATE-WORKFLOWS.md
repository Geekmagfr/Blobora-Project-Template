# CI du template — répartition des validations

Ce document décrit la répartition des contrôles dans les workflows GitHub Actions du template. Les workflows versionnés restent la source de vérité des commandes et conditions.

## Qualification

Les workflows sont déclenchés sur les pull requests sans filtre de chemins au niveau de l'événement. Un job léger compare les fichiers modifiés et sélectionne les validations pertinentes :

- **Changements applicatifs** : scripts CLI, profils, schémas, exemples, manifestes, tests et configuration exécutable. Ils déclenchent la suite CLI T2 et, si le générateur Project Hub est concerné, les tests T4.
- **Changements documentaires** : Markdown, contenu `hub/`, documentation, configuration MkDocs et dépendances de génération. Ils déclenchent le build strict et les contrôles de contenu Project Hub, sans lancer la suite unitaire CLI complète.
- **Changements de workflows** : fichiers YAML de `.github/workflows/`. Ils déclenchent une analyse syntaxique YAML dédiée. Les tests applicatifs ne sont ajoutés que si la PR contient aussi des changements applicatifs.

Une PR mixte cumule les familles de contrôles concernées.

## Workflows

| Workflow | Responsabilité |
|---|---|
| `t2-cli.yml` | Tests du CLI, des profils et des capacités applicatives T2/T5 ; qualification des changements et validation syntaxique des workflows |
| `t4-project-hub.yml` | Tests du générateur Project Hub lorsque son code change ; build strict et validation du contenu pour les changements documentaires |

Les jobs ignorés par une condition de qualification sont explicitement marqués `skipped`. Ils ne sont jamais présentés comme des validations réussies. Les jobs de qualification et les workflows restent présents sur chaque PR afin d'éviter les statuts obligatoires absents à cause d'un filtre de chemins.

## Limites

L'analyse Ruby valide la syntaxe YAML des workflows ; elle ne remplace pas une revue des permissions, déclencheurs, expressions, secrets et conditions. La revue humaine du pipeline reste obligatoire pour les changements sensibles.
