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

## CI-04.3 — Action composite Project Hub (pilote)

Les workflows Automotive et Slot Racing contiennent les mêmes quatre opérations après checkout : installation Python 3.11, installation des dépendances du dépôt, validation du Hub, build strict local puis build public. Le moteur commun est déjà identique (scripts/hub.py) ; les configurations et dépendances restent dans le dépôt consommateur.

Une [action composite GitHub](https://docs.github.com/en/actions/concepts/workflows-and-actions/reusing-workflow-configurations) mutualise les étapes dans `.github/actions/project-hub/action.yml` sans renommer le job `validate-and-build` des consommateurs. Un workflow réutilisable aurait modifié la hiérarchie des checks. Le pilote du Template utilise l'action locale et vérifie son exécution réelle. Le job consommateur conserve checkout, déclencheurs, runner et nom de contrôle ; l'action utilise le checkout du consommateur (pas celui du Template). La journalisation est regroupée en une étape, avec les commandes internes visibles dans les logs ; aucune erreur n'est ignorée.

Contrat : appel depuis la racine d'un checkout portant `requirements-hub.txt`, `scripts/hub.py`, `mkdocs.yml` et la configuration publique attendue par le script. Aucune entrée ou secret ; permissions lecture, pas d'artefact interne publié ni de déploiement. Les actions GitHub sont épinglées au SHA des versions v4/v5 déjà utilisées. Le consommateur choisit un SHA immuable du Template après revue, jamais main. Le pilote ne crée pas de nouveau runtime ou dépendance Python.

Ordre d'adoption : Template validé et fusionné, Automotive (même job et mêmes commandes), puis Slot Racing après preuve de parité Automotive. Vérifier les règles de protection disponibles ; aucun changement administratif. Rollback : rétablir les étapes locales du workflow précédent par revert de la PR consommateur. Les builds locaux restent indépendants de GitHub et exécutables avec les commandes existantes. Forgejo doit faire l'objet d'un essai distinct, sans garantie de compatibilité de l'action composite à ce stade. Le gain est la maintenance centralisée, pas une accélération démontrée (chaque dépôt doit toujours compiler son propre Hub).

## CI-04.4 — Pilote de déduplication et checks stables

Les PR 13 Automotive et 14 Slot Racing sont fusionnées : l'action commune est exécutée avec succès (runs 48322093931 et 48322711423). CI-04.3 est validé pour GitHub, sans preuve Forgejo.

T2 et T4 sont les premiers workflows concernés. Politique : PR sans filtre de chemins, push automatique limité à main (filtres existants conservés), dispatch manuel disponible y compris sur une branche sans PR. Les branches de développement doivent ouvrir une PR, même brouillon, pour obtenir ces contrôles automatiquement ; le dispatch permet aussi une validation avant ouverture. Les pushes sur main restent des validations distinctes, notamment après fusion. Ne pas assimiler le SHA de tête de PR à celui de la fusion de test. T1, OSV, Betterleaks, Zensical et le pilote Hub composite restent inchangés. Pas de suppression du doublon unittest T2/T4 dans ce lot : les qualifications ne sont pas strictement identiques.

La concurrence est limitée au même workflow et à la même PR ; les autres événements ont une clé unique par run et ne sont pas annulés. Les jobs T2 CI result et T4 CI result vérifient la réussite de la qualification, chaque sortie booléenne et chaque état réel ; un job non applicable doit être explicitement skipped, jamais assimilé à passed. T4 exige le job docs uniquement pour docs=true et app=false : le job app exécute déjà les builds. Un échec, une annulation, un état absent, une qualification invalide ou un skip inattendu échouent. Un run annulé n'est pas une preuve positive. Les anciens noms de jobs restent inchangés. Aucune protection n'est modifiée ; API main indique protected=false et liste des rulesets vide, accès direct à l'administration non garanti. Les deux nouveaux noms constituent des candidats aux checks requis, après validation explicite du mainteneur.

Référence : [syntaxe GitHub Actions et concurrence](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax). Pas d'action ni dépendance nouvelle. Alternative écartée pour ce pilote : déduplication par API des PR ouvertes, plus complexe, avec course entre push et ouverture de PR ; conservation de tous les événements de sécurité.

Baseline du 9 décembre 2026 : 8 push T2/T4 hors main accompagnés d'un run PR de même workflow et SHA de tête parmi 50 runs récents ; 24 jobs réussis, 229 s cumulées (runs 48320431849, 48320431637, 48320431229, 48320431213, 48320424249, 48320424139, 48317740044, 48317740029). Les preuves du push et de la fusion de test ne sont pas identiques ; ces chiffres quantifient le travail de branche potentiellement évitable, pas des minutes facturées ou des gains après. Les nouveaux jobs agrégés ont eux-mêmes un coût. Comparaison après fusion sur des PR et pushes main comparables, y compris branche sans PR et dispatch, et mesure de l'annulation sur mises à jour successives. Ne pas déclarer CI-04.4 terminé avant validation de ces scénarios. Retour arrière : revert de la PR ; aucune migration de protection incluse.
