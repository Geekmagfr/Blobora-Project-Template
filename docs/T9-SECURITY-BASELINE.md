# T9 — Socle initial de sécurité de la chaîne logicielle

## Périmètre du template

Le dépôt fournit des outils Python principalement fondés sur la bibliothèque standard et un générateur documentaire facultatif installé depuis `requirements-hub.txt`. Il ne publie actuellement ni binaire ni image conteneur. Les contrôles doivent donc viser d'abord les manifestes réellement présents, les workflows et les dépendances d'outillage.

## Contrôles automatisés introduits

- **Dependabot** surveille chaque semaine les dépendances Python déclarées et les références d'actions GitHub.
- **OSV-Scanner** analyse récursivement les manifestes et lockfiles reconnus lors des changements de dépendances, sur les push concernés, et selon une planification hebdomadaire.
- Le workflow dispose uniquement de `contents: read`, n'utilise aucun secret et désactive la persistance des identifiants Git au checkout.
- Les actions tierces de ce workflow sont épinglées à des SHA complets ; Dependabot suit les mises à jour de ces références.

Ces contrôles sont des points de départ. Ils ne constituent pas une preuve d'absence de vulnérabilité et ne remplacent ni l'analyse des composants embarqués ni une SBOM de livraison.

## Limites connues

- Le template ne possède pas encore de lockfile Python. Les versions directes de `requirements-hub.txt` sont fixées, mais la résolution transitive de l'environnement n'est pas entièrement verrouillée.
- OSV-Scanner ne peut analyser que les formats qu'il reconnaît et les informations présentes dans le dépôt. Les composants copiés, outils système, runtimes et dépendances obtenues hors gestionnaire peuvent échapper à la détection.
- La génération d'une SBOM de livraison sera définie avec le format de distribution réel. Une SBOM du seul dépôt source ne doit pas être présentée comme l'inventaire exhaustif d'un artefact qui n'existe pas.
- La détection des secrets au niveau du dépôt et les protections GitHub (secret scanning, push protection, Dependabot alerts, règles de protection de branche) nécessitent une vérification des réglages de la plateforme ; elles ne sont pas activées par la seule présence de fichiers dans Git.
- Les alertes doivent être triées selon l'exploitabilité, l'exposition, la disponibilité d'un correctif et le risque résiduel. Une exception doit être motivée, limitée dans le temps et revue.

## Étapes suivantes

1. Vérifier la couverture effective d'OSV sur les formats de dépendances du template et de dépôts dérivés.
2. Ajouter un contrôle de secrets adapté, sans exposer de secrets ni rendre les PR non fiables privilégiées.
3. Établir une SBOM CycloneDX ou SPDX par artefact livré, avec commit, outil, version, date et limites de couverture.
4. Évaluer provenance et attestations lorsque le projet produit des artefacts distribués.
5. Vérifier et documenter les réglages GitHub administratifs qui ne peuvent pas être contrôlés par les workflows.
6. Généraliser uniquement les contrôles compatibles avec les différents écosystèmes Blobora.

## Sources des outils

- [OSV-Scanner](https://github.com/google/osv-scanner) — Apache-2.0 ; analyse de dépendances et rapprochement avec la base OSV.
- [OSV-Scanner GitHub Action](https://github.com/google/osv-scanner-action) — Apache-2.0 ; action officielle pour intégrer le scanner aux workflows.
- [Dependabot](https://docs.github.com/code-security/dependabot) — service GitHub de suivi et de proposition de mises à jour.

Les versions d'actions utilisées dans les workflows sont épinglées à des commits précis ; les références doivent être mises à jour via une PR vérifiée, jamais par un déplacement manuel vers une branche mutable.
