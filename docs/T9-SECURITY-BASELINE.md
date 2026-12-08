# T9 — Socle initial de sécurité de la chaîne logicielle

## Périmètre du template

Le dépôt fournit des outils Python principalement fondés sur la bibliothèque standard et un générateur documentaire facultatif installé depuis `requirements-hub.txt`. Il ne publie actuellement ni binaire ni image conteneur. Les contrôles visent donc d'abord les manifestes réellement présents, les workflows et les dépendances d'outillage.

## Contrôles automatisés introduits

- **Dependabot** surveille chaque semaine les dépendances Python déclarées et les références d'actions GitHub.
- **OSV-Scanner** analyse récursivement les manifestes et lockfiles reconnus lors des changements de dépendances, sur les push concernés, et selon une planification hebdomadaire.
- Le workflow dispose uniquement de `contents: read`, n'utilise aucun secret et désactive la persistance des identifiants Git au checkout.
- Les actions tierces de ce workflow sont épinglées à des SHA complets ; Dependabot suit les mises à jour de ces références.

## Première alerte détectée et correction proposée

La première exécution réelle d'OSV-Scanner a analysé `requirements-hub.txt` et signalé sept avis affectant quatre paquets, dont un avis critique (CVSS 9.1) sur `certifi`. Les paquets signalés étaient `mkdocs-material`, `certifi`, `idna` et `pymdown-extensions`.

La version de Material pour MkDocs a été mise à jour de `9.6.14` à `9.8.2` dans cette PR. Cette version amont relève les versions minimales de plusieurs dépendances Python vulnérables. Une seconde exécution a confirmé la disparition des alertes Material et PyMdown, mais a encore signalé deux dépendances transitives : `certifi` (CVSS 9.1) et `idna` (CVSS 6.9).

Des pins explicites ont donc été ajoutés dans `requirements-hub.txt` : `certifi==2026.10.18` et `idna==3.15`. L'analyse OSV ne résolvant pas les plages de versions de la même façon qu'un installateur Python, ces deux dépendances transitives sont épinglées à leurs versions corrigées afin que le scanner et l'environnement installé partagent une référence non ambiguë. Sur le commit `0eb88e27be067c415d37e9f5bed2150343e89ec0`, OSV-Scanner a analysé les quatre paquets du manifeste et terminé avec `No issues found` (code 0). Le résultat est une photographie datée de ce manifeste, pas une garantie permanente : le scan planifié et les mises à jour restent nécessaires.

Références de l'alerte :
- [PYSEC-2026-4320 — certifi](https://osv.dev/vulnerability/PYSEC-2026-4320) : vulnérabilité critique liée à des autorités de certification compromises ; correctif à partir de certifi 2026.10.18.
- [PYSEC-2026-3864 — Material for MkDocs](https://osv.dev/vulnerability/PYSEC-2026-3864) : XSS DOM dans les suggestions de recherche ; correctif à partir de 9.7.7.

## Limites connues

- Le template ne possède pas encore de lockfile Python. Les versions directes de `requirements-hub.txt` sont fixées, mais la résolution transitive de l'environnement n'est pas entièrement verrouillée.
- OSV-Scanner ne peut analyser que les formats qu'il reconnaît et les informations présentes dans le dépôt. Les composants copiés, outils système, runtimes et dépendances obtenues hors gestionnaire peuvent échapper à la détection.
- La génération d'une SBOM de livraison sera définie avec le format de distribution réel. Une SBOM du seul dépôt source ne doit pas être présentée comme l'inventaire exhaustif d'un artefact qui n'existe pas.
- La détection des secrets au niveau du dépôt et les protections GitHub (secret scanning, push protection, Dependabot alerts, règles de protection de branche) nécessitent une vérification des réglages de la plateforme ; elles ne sont pas activées par la seule présence de fichiers dans Git.
- Les alertes doivent être triées selon l'exploitabilité, l'exposition, la disponibilité d'un correctif et le risque résiduel. Une exception doit être motivée, limitée dans le temps et revue.

## Pérennité du générateur documentaire

Material for MkDocs est en mode maintenance et sa fin de vie est annoncée au **5 mai 2027**. Les correctifs critiques et de sécurité sont annoncés jusqu'à cette date, mais le développement des fonctionnalités est désormais concentré sur Zensical.

Zensical est le successeur officiel, publié sous licence MIT, compatible avec une grande partie des projets MkDocs existants et capable de lire leur `mkdocs.yml`. La version 0.1.x reste toutefois en bêta. Une migration ne doit donc pas être faite à l'aveugle.

Décision proposée :
1. conserver temporairement Material 9.8.2 pour corriger les vulnérabilités immédiates ;
2. ajouter une évaluation parallèle de Zensical sur les configurations locale et publique du Project Hub ;
3. comparer navigation, recherche, rendu, liens, génération publique et tests stricts ;
4. décider de la migration après preuves, avec une échéance avant le 5 mai 2027.

Sources :
- [Annonce de fin de vie Material for MkDocs](https://squidfunk.github.io/mkdocs-material/changelog/)
- [Guide officiel de migration vers Zensical](https://zensical.org/docs/compatibility/mkdocs/migration/)
- [Zensical sur PyPI — version, licence et provenance](https://pypi.org/project/zensical/)

## Contrôles complémentaires

Le scan des secrets et le banc d'essai Zensical sont détaillés dans [T9 — Détection des secrets et évaluation de Zensical](T9-SECRET-SCANNING.md). Ils sont exécutés dans un workflow dédié afin de séparer les objectifs de détection et de comparaison des builds.

## Étapes suivantes

1. Vérifier en CI la couverture réelle d'OSV sur les formats de dépendances du template et de dépôts dérivés.
2. Ajouter un contrôle de secrets adapté, sans exposer de secrets ni rendre les PR non fiables privilégiées.
3. Établir une SBOM CycloneDX ou SPDX par artefact livré, avec commit, outil, version, date et limites de couverture.
4. Évaluer provenance et attestations lorsque le projet produit des artefacts distribués.
5. Vérifier et documenter les réglages GitHub administratifs qui ne peuvent pas être contrôlés par les workflows.
6. Évaluer la migration de Material for MkDocs vers Zensical avant la fin de vie amont.
7. Généraliser uniquement les contrôles compatibles avec les différents écosystèmes Blobora.

## Sources des outils de sécurité

- [OSV-Scanner](https://github.com/google/osv-scanner) — Apache-2.0 ; analyse de dépendances et rapprochement avec la base OSV.
- [OSV-Scanner GitHub Action](https://github.com/google/osv-scanner-action) — Apache-2.0 ; action officielle pour intégrer le scanner aux workflows.
- [Dependabot](https://docs.github.com/code-security/dependabot) — service GitHub de suivi et de proposition de mises à jour.

Les versions d'actions utilisées dans les workflows sont épinglées à des commits précis ; les références doivent être mises à jour via une PR vérifiée, jamais par un déplacement manuel vers une branche mutable.
