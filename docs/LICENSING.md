# Licences, dépendances et provenance

## Licence de ce dépôt

Le code de Blobora Project Template est distribué sous **GNU Affero General Public License version 3 (AGPLv3)**, comme Blobora Portal. Le texte complet est fourni dans [LICENSE](../LICENSE). Identifiant SPDX : `AGPL-3.0-only`.

Les droits sur le nom et le logo Blobora sont distincts de la licence du code. Les conditions de référence sont décrites dans [TRADEMARKS.md](../TRADEMARKS.md). Un fork doit choisir son propre nom et son propre logo ; une mention descriptive « basé sur Blobora » reste possible sans suggérer d'affiliation officielle.

Les projets créés à partir de ce template doivent choisir et documenter leur propre licence : la licence du template ne doit pas être propagée automatiquement sans examiner les choix du projet dérivé, les éléments repris et les obligations applicables.


## Principe

Aucune intégration de code, bibliothèque, modèle, dataset, police, image, documentation ou ressource externe ne doit être faite sans identifier sa provenance et les conditions applicables.

La présence d'un fichier `LICENSE` à la racine d'un dépôt ne prouve pas automatiquement que tous ses contenus sont couverts par cette licence. Vérifier notices, sous-répertoires, fichiers tiers et dépendances transitives.

## Avant intégration

1. Identifier précisément composant, version et source.
2. Relever la licence au niveau du projet et, si nécessaire, des fichiers.
3. Examiner obligations : attribution, conservation des notices, partage des modifications, source correspondante, brevets, marques, redistribution et restrictions d'usage.
4. Identifier les licences des dépendances directes et transitives.
5. Vérifier compatibilité avec la licence et le mode de distribution du projet.
6. Documenter éléments importés, modifiés et conservés.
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

## Outils possibles

Selon le projet, étudier SPDX, REUSE Specification et `reuse lint`, ScanCode Toolkit, SBOM (SPDX ou CycloneDX), scanners de dépendances et d'avis de sécurité adaptés à l'écosystème.

Ne pas imposer tous ces outils à chaque projet. Choisir un ensemble proportionné au risque et à la distribution.

## Registre

Créer selon les besoins un registre dans `docs/research/` ou `THIRD_PARTY_NOTICES.md`. Une SBOM générée est un artefact de vérification, pas un substitut à la revue.
