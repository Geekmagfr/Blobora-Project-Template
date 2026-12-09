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


## CI-04.2 — Classificateur commun portable

Le Template pilote `scripts/ci_changes.py`, sans dépendance nouvelle (Git et Python 3.11+ déjà déclarés). Les profils fixes template-cli et template-hub conservent les différences existantes ; portal et local-manager sont proposés pour une adoption ultérieure, non déployée. Le script ne lit ni n'exécute de commande provenant d'un manifeste. Les workflows conservent leurs noms, jobs, conditions et suites de tests ; seul le mécanisme de qualification est remplacé.

Pour une PR, comparer le SHA de la base au SHA du commit effectivement testé (fusion de test GitHub). Pour un push, utiliser before et le commit testé. Vérifier les SHA complets et l'ascendance ; Git fournit des chemins délimités par NUL et les renommages sont traités comme suppression + ajout. Un événement manuel, une référence manquante, un historique divergent, un checkout différent, un diff vide ou une erreur Git déclenche les trois familles. Les chemins inconnus déclenchent les contrôles applicatifs ; les contrats non Markdown sous docs/hub déclenchent aussi les contrôles applicatifs. Une modification du classificateur ou de ses tests déclenche toutes les familles. Les sorties GitHub sont limitées à trois booléens ; le résumé JSON ne contient aucun chemin ou contenu issu de la PR.

Exemple local depuis la racine (les deux SHA doivent désigner le dépôt local, head doit correspondre au checkout) :

    python3 scripts/ci_changes.py --profile template-cli --event push --base "$(git rev-parse HEAD^)" --head "$(git rev-parse HEAD)"
    python3 -m unittest discover -s tests -p test_ci_changes.py -v

Le pilote n'introduit pas de service ni de dépendance inter-dépôt. L'alternative d'un filtre Actions tiers reste à évaluer si le besoin évolue ; la logique spécifique aux profils et aux comparaisons Git justifie ici un script minimal, fondé sur Git et la bibliothèque standard. La parité Forgejo réelle, l'adoption Portal/Local Manager, la réduction des durées et les protections agrégées feront l'objet des lots suivants. Aucun gain n'est encore mesuré.
