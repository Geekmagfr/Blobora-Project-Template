# Licences, dépendances et provenance

## Licence de ce dépôt

Le code de Blobora Project Template est distribué sous **GNU Affero General Public License version 3 (AGPLv3)**, comme Blobora Portal. Le texte complet est fourni dans [LICENSE](../LICENSE). Identifiant SPDX : AGPL-3.0-only.

Les droits sur le nom et le logo Blobora sont distincts de la licence du code. Les conditions de référence sont décrites dans [TRADEMARKS.md](../TRADEMARKS.md). Un fork doit choisir son propre nom et son propre logo ; une mention descriptive « basé sur Blobora » reste possible sans suggérer d'affiliation officielle.

Les projets créés à partir de ce template doivent choisir et documenter leur propre licence : la licence du template ne doit pas être propagée automatiquement sans examiner les choix du projet dérivé, les éléments repris et les obligations applicables.

## Principe

Aucune intégration de code, bibliothèque, modèle, dataset, police, image, documentation ou ressource externe ne doit être faite sans identifier sa provenance et les conditions applicables.

La présence d'un fichier LICENSE à la racine d'un dépôt ne prouve pas automatiquement que tous ses contenus sont couverts par cette licence. Vérifier notices, sous-répertoires, fichiers tiers et dépendances transitives.

## Avant intégration

1. Identifier précisément composant, version et source.
2. Relever la licence au niveau du projet et, si nécessaire, des fichiers.
3. Examiner obligations : attribution, conservation des notices, partage des modifications, source correspondante, brevets, marques, redistribution et restrictions d'usage.
4. Identifier les licences des dépendances directes et transitives.
5. Vérifier compatibilité avec la licence et le mode de distribution du projet.
6. Documenter éléments importés, modifiés et conservés dans docs/research/third-party-components.json.
7. Faire examiner les cas ambigus avant intégration.

## Décisions

- Licence absente ou inconnue : ne pas supposer que le contenu est libre ; bloquer l'intégration jusqu'à clarification.
- Licence incompatible ou obligations non acceptables : ne pas intégrer.
- Conditions ambiguës : demander une revue compétente.
- Une dépendance doit être justifiée par son utilité, sa maintenance, sa sécurité, sa licence et son coût de mise à jour.

Les outils automatisés peuvent détecter licences déclarées, notices manquantes ou incompatibilités probables. Ils ne remplacent pas une analyse juridique complète et ne délivrent pas un feu vert juridique.

## Traçabilité minimale

Pour chaque composant externe intégré, conserver :
- nom et URL source ;
- version, tag ou commit exact ;
- licence et URL de la licence ;
- date de vérification ;
- fichiers importés ou modifiés ;
- notices de copyright et attributions requises ;
- modifications locales ;
- raison de l'intégration ;
- résultat de l'analyse de compatibilité et personne ayant validé.

## Outils et stratégie proportionnée

- **Inventaire générique :** python3 scripts/t1.py inventory repère les fichiers manifestes connus, les fichiers de licence et les déclarations SPDX explicites. Il ne prétend pas résoudre les graphes transitifs.
- **REUSE :** outil spécialisé pour vérifier les métadonnées de licence et les notices fichier par fichier.
- **ScanCode Toolkit :** analyse plus approfondie des licences, copyrights et composants ; à réserver aux audits où le coût d'installation/exécution est justifié.
- **SBOM :** générer un format SPDX ou CycloneDX avec l'outil natif de l'écosystème ou un outil spécialisé, puis conserver version, date et périmètre du scan.

### REUSE en local

Installation isolée recommandée via pipx :

    pipx run --spec reuse==6.2.0 reuse lint

### REUSE avec Docker

Docker est facultatif. Il est pertinent pour isoler l'outil et éviter d'installer ses dépendances dans l'environnement du projet :

    docker run --rm --volume "$PWD:/data" fsfe/reuse:6.2.0 lint

Ne pas monter le dépôt en écriture pour une simple vérification. Pour générer une SBOM, définir explicitement le chemin de sortie et vérifier le diff avant de conserver le fichier.

## Recherche des alternatives propriétaires

La recherche commence par les projets et composants open source. Les alternatives propriétaires, commerciales ou non libres ne sont recherchées que sur demande explicite du mainteneur. Cette recherche complémentaire doit être séparée du registre open source et ne doit pas conduire à réutiliser du contenu protégé.

## Registre

- Les projets similaires étudiés sont archivés dans docs/research/projects/.
- Les composants effectivement intégrés sont déclarés dans docs/research/third-party-components.json.
- Les rapports détaillés d'audit et inventaires générés sont conservés localement dans .local/ par défaut, sauf décision de versionner un artefact utile et reproductible.

Voir [RESEARCH-AND-REUSE.md](RESEARCH-AND-REUSE.md) et [docs/research/README.md](research/README.md).
