# CI-03 — Contrat déclaratif du catalogue de validations

## Objectif et périmètre

Le catalogue `.blobora-validation.json` décrit les contrôles qu'un projet promet ou recommande, leur portée et l'endroit où trouver leur preuve. Il permet à un outil comme Blobora Local Manager de présenter les validations attendues et, ultérieurement, de rapprocher ces déclarations des exécutions CI.

Ce fichier est un **inventaire déclaratif**, pas un moteur de workflow. Il ne remplace pas les workflows versionnés, qui restent l'unique source de vérité des commandes, conditions, dépendances et étapes réellement exécutées. Le catalogue ne peut ni déclencher ni autoriser une exécution.

Le format v1 est défini par [`schemas/validation-catalog.schema.json`](../schemas/validation-catalog.schema.json). Un exemple commenté au niveau du dépôt est fourni dans [`examples/validation-catalog.example.json`](../examples/validation-catalog.example.json).

## Principes non négociables

- Aucun champ de commande, script, argument, shell, installateur ou URL d'exécution.
- Aucun secret, jeton, chemin personnel ou donnée sensible.
- Les identifiants de contrôle sont stables, uniques dans le catalogue et indépendants du nom affiché. Le schéma JSON ne pouvant pas imposer l'unicité d'une propriété à travers les objets d'un tableau, le consommateur doit vérifier explicitement les doublons.
- Les références de workflow et de job sont des localisateurs informatifs ; elles ne sont jamais interprétées comme des commandes.
- Une déclaration ne prouve pas qu'un contrôle s'est exécuté. Seule une preuve provenant du système d'exécution ou une validation manuelle enregistrée peut produire un résultat.
- Un contrôle absent, inconnu ou sans preuve ne peut jamais être considéré comme réussi.
- Les contrôles manuels et matériels restent explicitement identifiés ; une simulation ne vaut pas validation réelle.
- Le catalogue peut être incomplet pendant une migration ; l'outil consommateur doit signaler les informations absentes plutôt que les inventer.

## Structure v1

Le document contient :

| Champ | Rôle |
|---|---|
| `schema_version` | Version entière du format, actuellement `1` |
| `project` | Identifiant lisible du projet |
| `description` | Description facultative du catalogue |
| `checks` | Liste des contrôles déclarés |

Chaque contrôle définit :

- `id` : identifiant stable, en minuscules, adapté aux références et rapports ;
- `name` et `description` : libellés lisibles ;
- `category` : famille normalisée (code, tests, compatibilité, sécurité, contrats, documentation, livraison ou infrastructure) ;
- `level` : niveau de validation de la stratégie CI-01 ;
- `gate` : effet attendu sur la décision (bloquant, informatif ou manuel) ;
- `required` : indique si le projet considère ce contrôle comme attendu dans son périmètre ;
- `platforms` : plateformes auxquelles le contrôle s'applique ;
- `execution` : mode et localisation de la preuve attendue.

### Modes de preuve

- `github_actions` : référence un fichier workflow et un nom de job existants. Ce sont des identifiants de navigation uniquement. Le consommateur doit vérifier l'existence réelle du workflow/job via l'API ou le dépôt ; le catalogue ne certifie pas leur état.
- `manual` : indique qu'une vérification humaine ou matérielle est nécessaire. Le catalogue ne peut pas déclarer cette vérification accomplie.

Un contrôle `manual` doit utiliser `gate: "manual"`. Un contrôle `github_actions` peut être `blocking` ou `advisory`. La valeur `required` exprime l'attente du projet ; elle ne doit pas être déduite automatiquement de la présence d'un job CI.

## Résultats normalisés

Les états de résultat restent ceux de CI-01 :

- `passed` : preuve d'exécution réussie ;
- `failed` : preuve d'exécution échouée ;
- `skipped` : exécution volontairement omise selon une condition connue ;
- `not_applicable` : contrôle hors périmètre ;
- `manual_required` : validation humaine ou matérielle encore attendue.

Le catalogue ne stocke pas de résultats. Les résultats sont dynamiques et doivent être collectés auprès du fournisseur CI ou saisis dans un mécanisme de preuve manuelle distinct. Un futur contrat de rapport pourra préciser l'horodatage, le commit concerné, le fournisseur, l'identifiant d'exécution, le lien vers les logs et l'auteur d'une validation manuelle.

## Règles de consommation par les outils

1. Lire et valider le JSON contre le schéma v1.
2. Traiter toutes les valeurs comme des données non fiables.
3. Ne jamais exécuter de contenu du catalogue ni suivre automatiquement ses URL (aucune URL d'exécution n'est prévue).
4. Pour une référence GitHub Actions, vérifier le workflow et le job dans le dépôt et interroger le fournisseur pour obtenir un résultat lié au commit exact.
5. Refuser de transformer une absence de run, un job inconnu, une exécution annulée ou un résultat ambigu en `passed`.
6. Afficher séparément les contrôles automatisés, les contrôles manuels et les validations non applicables.
7. Ne pas confondre `required` avec « bloquant » : le champ `gate` porte explicitement cette distinction.
8. Ne pas installer d'outil, lancer de service ou modifier le dépôt à partir de ce catalogue.

## Compatibilité et évolution

La version 1 est volontairement limitée aux métadonnées de contrôle et à la localisation des preuves GitHub Actions ou manuelles. Elle ne décrit ni les commandes, ni les conditions détaillées des workflows, ni les dépendances, ni les rapports d'exécution.

Toute évolution incompatible exige une nouvelle version de schéma et une stratégie de migration explicite. Les consommateurs doivent refuser une version majeure/inconnue plutôt que l'interpréter de façon permissive.

## Critères d'acceptation CI-03

- Le schéma interdit les propriétés inconnues et les champs exécutables.
- L'exemple est un JSON valide conforme au schéma.
- Les contrôles manuels ne peuvent pas être présentés comme des contrôles CI réussis.
- Les références workflow/job restent des localisateurs, jamais des instructions.
- Les règles communes des agents expliquent quand et comment maintenir le catalogue.
- L'adoption réelle et la collecte de preuves par Local Manager restent des étapes ultérieures, non revendiquées par ce jalon.
