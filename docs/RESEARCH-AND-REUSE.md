# Recherche de l'existant et réutilisation

## Objectif

Éviter de réinventer inutilement, identifier les solutions éprouvées, comprendre les limites de l'état de l'art et prendre des décisions de réutilisation informées.

## Périmètre par défaut

Rechercher d'abord les solutions **open source / libres** : GitHub, GitLab, Codeberg et forges spécialisées ; documentation officielle et registres de paquets ; communautés et projets reconnus.

La recherche d'équivalents propriétaires, commerciaux ou non libres est effectuée uniquement sur demande explicite du porteur de projet.

## Méthode

1. Décrire le problème, mots-clés, synonymes et contraintes.
2. Identifier plusieurs candidats pertinents.
3. Vérifier dépôt officiel, documentation et sources de licence.
4. Examiner activité, releases, issues, mainteneurs, tests, plateformes et dépendances.
5. Évaluer adéquation fonctionnelle, qualité, sécurité, portabilité et coût d'intégration.
6. Relever limites et incertitudes.
7. Comparer : réutiliser tel quel, dépendre d'une bibliothèque, adapter/forker, s'inspirer sans copier, développer ou écarter.
8. Archiver les résultats utiles dans `docs/research/projects/` et le rapport de synthèse dans `docs/research/reports/`.

## Archivage obligatoire des candidats pertinents

Chaque candidat qui influence une décision ou mérite d'être retrouvé reçoit une fiche fondée sur [le modèle de fiche projet](research/PROJECT-RECORD-TEMPLATE.md). Conserver :
- nom, description et catégorie ;
- URL officielle du dépôt et documentation ;
- date de consultation ;
- version, release ou commit examiné ;
- licence annoncée et vérification effectuée ;
- état du projet et indices de maintenance ;
- technologies et architecture ;
- fonctionnalités utiles, limites et risques ;
- décision et justification ;
- éléments réutilisés, le cas échéant, avec provenance.

Un index `docs/research/README.md` permet de retrouver les fiches par nom, domaine, catégorie et décision. Un futur outil local pourra régénérer cet index depuis les métadonnées ; il ne doit pas inventer ni compléter les faits manquants.

## Actualité et fiabilité

Une fiche est une photographie datée, pas une garantie actuelle. Avant d'intégrer un projet, revérifier sa licence, version, maintenance, vulnérabilités et conditions d'utilisation. Privilégier les sources primaires.

Ne pas confondre popularité, activité récente et qualité. Documenter les limites des informations impossibles à vérifier.

## Respect des droits

S'inspirer d'une idée ou d'un comportement observable ne donne pas le droit de copier du code, documentation, assets, marques ou éléments protégés. Toute réimplémentation doit être conçue indépendamment et respecter les droits applicables.


## Outils de recherche et provenance

- Les fiches de projets étudiés sont archivées dans `docs/research/projects/` avec leur métadonnée `project.json`.
- Les composants réellement intégrés sont enregistrés séparément dans `docs/research/third-party-components.json`.
- L'index et l'inventaire sont produits par `scripts/t1.py` ; les écritures sont opt-in.
- L'inventaire générique ne constitue pas une SBOM complète et ne décide pas de la compatibilité juridique.
- Les alternatives propriétaires/non libres ne sont recherchées que sur demande explicite.
