# Manifeste d'environnement Blobora

## Objectif et emplacement

Chaque dépôt Blobora maintient un fichier `.blobora-environment.json` à sa racine. Il décrit les composants, outils et ressources nécessaires pour travailler sur le projet ou l'exécuter. Il constitue la source de vérité déclarative consommable par Blobora Local Manager et d'autres outils.

Le format est défini par [`schemas/environment-manifest.schema.json`](../schemas/environment-manifest.schema.json). La version initiale est `schema_version: 1`.

## Ce qui doit être déclaré

Déclarer les besoins directs du projet, et non recopier sans discernement l'intégralité d'un arbre de dépendances transitives déjà géré par un gestionnaire de paquets.

Inclure les besoins nécessaires à un ou plusieurs des usages suivants :
- développement et contribution ;
- compilation ou génération ;
- tests et validation ;
- exécution du produit ;
- déploiement et exploitation ;
- documentation et fabrication, lorsque pertinent.

Les catégories admises sont `runtime`, `sdk`, `cli`, `library`, `service`, `hardware`, `application` et `toolchain`. Les usages sont précisés dans `scopes`. Chaque entrée indique si elle est obligatoire, les plateformes concernées et, lorsque connue, la contrainte de version.

Une dépendance indirecte n'est pas à déclarer individuellement si elle est entièrement pilotée et verrouillée par le gestionnaire de dépendances du projet. Elle reste couverte par les fichiers lock, SBOM et outils d'audit adaptés.

## Détection sûre

Le manifeste est une donnée non fiable provenant du dépôt. Il ne doit jamais devenir un mécanisme d'exécution.

Types de détection :
- `executable` : vérifier uniquement la présence d'un exécutable via les mécanismes du système. `command` est un nom simple, pas une ligne de commande. `version_probe` est un identifiant de sonde connu de l'outil consommateur ; ce n'est jamais un argument de commande fourni par le dépôt.
- `project_file` : vérifier l'existence d'un fichier relatif au dépôt, par exemple un fichier de configuration ou de verrouillage.
- `manual` : contrôle nécessitant une confirmation ou une vérification humaine, notamment matériel physique ou service externe.

Un consommateur ne lance jamais une commande arbitraire, un script, un installateur ou une URL déclarés dans ce fichier. Il ne doit pas suivre de lien d'installation automatiquement. Les sondes de version sont choisies dans un registre de confiance maintenu par l'outil local, pas définies librement par le dépôt.

Les chemins `project_file` sont relatifs à la racine du dépôt. Le consommateur doit refuser les chemins absolus, les traversées `..` et toute résolution qui sort du dépôt, y compris via un lien symbolique. Si un identifiant `version_probe` n'existe pas dans son registre de confiance, le consommateur indique que la version n'a pas pu être vérifiée ; il ne tente pas d'interpréter ou d'exécuter une commande de remplacement.

## Règles de maintenance par les agents

1. Lire le manifeste avant toute intervention technique.
2. Lorsqu'un outil, composant, SDK, runtime, service ou matériel devient nécessaire, créer ou mettre à jour son entrée dans la même PR que le changement qui l'introduit.
3. Mettre à jour le manifeste si une dépendance est supprimée, remplacée, rendue facultative ou change de version minimale/plateforme.
4. Comparer les déclarations aux fichiers de dépendances, scripts de build, CI, tests, documentation d'installation et architecture réelle.
5. Déclarer les besoins directs du projet ; ne pas inventer une dépendance ni déclarer comme obligatoire un outil seulement utilisé ponctuellement.
6. Séparer clairement les besoins obligatoires et facultatifs, et préciser les usages dans `scopes`.
7. Indiquer une contrainte de version vérifiable et les plateformes réellement supportées lorsque ces informations sont connues. Ne pas inventer de borne supérieure.
8. Si une version ou un besoin est incertain, le signaler dans la PR et ne pas transformer une hypothèse en exigence.
9. Ne jamais placer de secret, jeton, mot de passe, chemin personnel ou valeur de configuration sensible dans le manifeste.
10. Valider le JSON et le schéma avant de soumettre la PR.

Toute modification de dépendance directe doit donc inclure la mise à jour du manifeste dans la même PR. Une exception doit être explicitement justifiée par le mainteneur.

## Relation avec les autres fichiers

| Fichier | Responsabilité |
|---|---|
| `.blobora-environment.json` | Besoins et composants nécessaires, sous forme déclarative |
| `.blobora.toml` | Contrôles déterministes que le projet propose d'exécuter explicitement |
| `requirements.txt`, lockfiles, manifestes de paquets | Résolution détaillée des dépendances gérées par les écosystèmes |
| `docs/PROJECT-PROFILE.md` | Consignes et vérifications propres aux domaines activés |
| CI et scripts de build | Vérifications réellement exécutées dans les environnements concernés |

Le manifeste d'environnement n'installe rien et ne remplace ni les lockfiles, ni les SBOM, ni les contrôles de licences.

## Exemple

Le fichier `.blobora-environment.json` présent à la racine de ce dépôt sert d'exemple réel pour le template : Git et Python sont nécessaires au développement ; MkDocs est facultatif pour le Project Hub.
