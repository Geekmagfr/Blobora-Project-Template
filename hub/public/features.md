# Fonctionnalités

**État : disponible — T0**

## Gouvernance et mémoire durable
Un contrat commun pour les agents, des règles de recherche et de réutilisation, une gouvernance humaine et une mémoire du projet versionnée dans Git.

**État : disponible — T1**

## Recherche et provenance
Fiches de recherche structurées, registre distinct des composants intégrés, index et inventaire initial des manifestes et licences. L'inventaire générique n'est pas une SBOM complète et ne délivre pas d'avis juridique.

**État : disponible — T2**

## Outils locaux et réduction des tokens
CLI Python sans dépendances pour l'inventaire, la sélection de contexte, la validation documentaire et l'exécution explicite de contrôles déterministes. Les rapports locaux sont exclus de Git.

**État : disponible — T3**

## Workflow d'ingénierie
Traçabilité proportionnée au risque : besoin, exigences, spécifications, ADR, tâches, tests, revue et livraison. Les modèles couvrent les projets logiciels et non logiciels.

**État : disponible — T4**

## Project Hub
Mini-site statique avec vitrine publique et documentation interne. Prévisualisation locale interactive et build public distinct, sans base de données.

**État : disponible — T5**

## Profils spécialisés et initialisation
Sept profils optionnels : logiciel, web, Android, systèmes embarqués, électronique, CAO/3D et infrastructure. Un assistant CLI interactif initialise les métadonnées et génère les consignes actives sans modifier le code du projet.

Voir [le catalogue des profils et la procédure d'initialisation](profiles.md).

## Limites actuelles
- Les profils sont des consignes et listes de vérification, pas des toolchains installées automatiquement.
- Les audits de licences et SBOM sont guidés par écosystème, mais restent à configurer et exécuter selon les dépendances réelles du projet.
- Les validations multi-plateforme et les essais sur plusieurs projets dérivés restent à effectuer.
