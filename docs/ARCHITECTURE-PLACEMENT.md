# Qualification architecturale et choix du dépôt

## Objectif

Choisir la bonne frontière de projet avant de réaliser une idée. Blobora privilégie des projets autonomes reliés par des contrats stables, sans transformer une plateforme en dépôt monolithique ni multiplier artificiellement les dépôts.

Cette grille complète les principes de conception et le workflow d'ingénierie. Elle ne prescrit ni langage, ni framework, ni architecture distribuée par défaut.

## 1. Les catégories

| Catégorie | Définition | Emplacement habituel |
|---|---|---|
| Cœur de plateforme | Services transversaux nécessaires au fonctionnement, à la sécurité ou à l'orchestration | Dépôt de la plateforme |
| Module natif | Fonction métier intégrée au modèle d'exécution, aux données et au cycle de vie de la plateforme | Dépôt de la plateforme, dossier de module |
| Projet indépendant | Application, outil ou service autonome, réutilisable ailleurs ou avec son propre cycle de vie | Dépôt dédié |
| Module externe / adaptateur | Projet indépendant qui expose un point d'intégration à la plateforme | Dépôt du projet, contrat/adaptateur versionné |
| Intégration d'un tiers | Connexion à un logiciel existant sans en réécrire le cœur | Adaptateur dans le dépôt qui en est responsable, ou dépôt séparé si autonomie réelle |

Ces catégories décrivent des responsabilités et des frontières, pas des niveaux de qualité. Un projet peut être autonome et compatible avec la plateforme sans devenir un module officiel.

## 2. Grille de décision

Évaluer et documenter les questions suivantes :

1. **Autonomie fonctionnelle** — Le produit a-t-il une utilité cohérente sans la plateforme ?
2. **Réutilisation** — D'autres projets ou utilisateurs pourraient-ils l'utiliser indépendamment ?
3. **Cycle de vie** — Ses versions, publications, mainteneurs ou priorités peuvent-ils évoluer séparément ?
4. **Responsabilités** — Le code appartient-il au domaine du cœur, à un module métier, à un moteur autonome ou à un adaptateur ?
5. **Technologies et exécution** — Le projet impose-t-il un runtime, des dépendances, du matériel ou des environnements distincts ?
6. **Données et sécurité** — A-t-il ses propres données, identités, permissions, secrets ou frontières de confiance ?
7. **Maintenance** — Le coût d'un dépôt séparé est-il compensé par l'autonomie obtenue ?
8. **Existant** — Un projet libre, un dépôt Blobora ou un composant déjà maintenu répond-il au besoin ?

Aucun score automatique ne remplace le jugement. La décision doit expliquer les critères déterminants et les compromis.

## 3. Règles pratiques

### Garder dans le dépôt de la plateforme

- Le mécanisme de découverte et de chargement des modules.
- Les permissions, l'identité, les contrats communs et les services transversaux.
- Une fonctionnalité qui n'a de sens que dans le cycle de vie de la plateforme et qui partage légitimement ses invariants.

### Créer ou conserver un dépôt indépendant

- Une application qui peut être installée et utilisée seule.
- Un moteur ou outil réutilisable par plusieurs interfaces ou plateformes.
- Un produit ayant un rythme de publication, des dépendances ou un environnement d'exécution distincts.
- Un projet dont le développement doit rester possible sans connaître l'implémentation interne de la plateforme.

### Relier sans fusionner

Si un projet indépendant est utile depuis la plateforme, créer un adaptateur respectant un contrat public. L'application conserve son cœur métier, ses tests et son cycle de versionnement. La plateforme conserve la responsabilité de l'intégration, des permissions qu'elle accorde et de l'expérience de lancement.

Ne pas confondre « visible depuis la plateforme », « installé par la plateforme », « exécuté dans le processus de la plateforme » et « module officiel ». Ce sont quatre propriétés différentes.

### Éviter la fragmentation

Ne pas créer un dépôt pour une classe, une bibliothèque interne, un thème, un widget simple ou une fonctionnalité fortement couplée au modèle de données du produit. Une extraction ultérieure reste possible si une autonomie réelle apparaît.

## 4. Contrat d'intégration avec Blobora Portal

Portal possède déjà un contrat de module et un manifeste déclaratif `module.json`, un catalogue signé, des règles de compatibilité, des dépendances, des environnements et des niveaux de confiance. Les projets candidats doivent réutiliser ces mécanismes lorsqu'ils sont applicables : ne pas inventer un manifeste concurrent.

Un projet externe peut être intégré de plusieurs façons, selon son mode d'exécution :

- **Module PHP Portal** : respecte le contrat de module documenté dans `docs/DEVELOPPER_UN_MODULE.md`, avec son `module.json`.
- **Application ou service autonome** : exposer une interface ou une API explicitement documentée ; l'adaptateur Portal gère la connexion et les états, sans prétendre que le logiciel externe est chargé comme du PHP.
- **Logiciel tiers existant** : utiliser son API, son protocole ou son mécanisme d'authentification officiel ; documenter les limites et la responsabilité de chaque côté.
- **Outil local ou matériel** : passer par un agent, un service ou un connecteur à permissions limitées ; ne pas exposer directement les secrets ou accès système au navigateur.

Le contrat précis (API, événements, OIDC, processus, réseau, fichiers, etc.) est choisi après analyse du besoin. Il doit être versionné, documenté, testable et compatible avec une évolution indépendante.

## 5. Confiance et statut officiel

Distinguer explicitement :

1. **Projet indépendant** : aucune garantie de compatibilité Portal.
2. **Compatible Portal** : respecte un contrat d'intégration identifié et une version donnée.
3. **Module tiers** : installé dans le mécanisme prévu par Portal et présenté avec son niveau de confiance réel.
4. **Module officiel** : statut accordé après revue et publication par le processus officiel ; ne découle ni du nom, ni du manifeste, ni d'une simple compatibilité.
5. **Référencé au catalogue** : présent dans un catalogue signé et vérifié. Le référencement est une opération distincte de l'exécution et de l'approbation de confiance.

Pour Portal, le niveau de confiance doit rester explicite : un module PHP tiers s'exécute avec les privilèges du portail et ne constitue pas un bac à sable. Une signature établit la provenance et l'intégrité, pas l'innocuité du code ni une approbation automatique.

Les permissions déclarées sont des demandes ou des capacités attendues ; seule la plateforme accorde les droits effectifs. Les données d'un manifeste ou d'un catalogue sont non fiables jusqu'à validation.

## 6. Processus obligatoire pour les agents IA

Avant la réalisation d'une idée ou d'une nouvelle capacité :

1. Relire la demande, les décisions validées et les critères d'acceptation.
2. Examiner le dépôt courant et les dépôts Blobora pertinents.
3. Rechercher les composants et projets existants, notamment open source, et examiner licences, provenance, maintenance et sécurité.
4. Classer le besoin selon les catégories de cette grille.
5. Déterminer le ou les dépôts responsables et justifier ce choix.
6. Décrire les composants réutilisés, interfaces, dépendances, environnements, permissions et frontières de confiance.
7. Déterminer si une intégration Portal est utile et, le cas échéant, quel contrat existant réutiliser ou faire évoluer.
8. Définir les tests d'autonomie, de compatibilité et d'intégration.
9. Ajouter les tâches, dépendances et critères de fin aux roadmaps appropriées.

### Niveau de formalisation

- **Faible** — correction locale : classification brève dans la tâche, sans ADR systématique.
- **Moyen** — nouvelle fonction ou module : proposition de dépôt, dépendances, contrat et tests.
- **Élevé** — nouveau dépôt, migration, changement de contrat, sécurité, données ou frontière de confiance : options comparées, ADR et validation préalable du mainteneur.

L'agent peut poursuivre sans question lorsque le choix est évident, réversible et conforme aux décisions existantes. Il doit demander l'accord du mainteneur avant de créer un nouveau dépôt, déplacer un projet, imposer une dépendance forte, modifier un contrat public ou engager une décision structurante non approuvée.

## 7. Exemple de qualification

| Besoin | Qualification indicative | Justification |
|---|---|---|
| Découverte et chargement des modules | Cœur Portal | Responsabilité transversale et autorité de sécurité |
| Petit widget d'état propre à Portal | Module natif | Dépend du contexte et des services du portail |
| Visionneuse GPS avec ouverture GPX, cartographie et export | Projet indépendant | Utilité autonome ; Portal peut fournir un adaptateur |
| Connecteur vers OpenLap | Intégration d'un tiers | OpenLap conserve son moteur et son interface |
| Bibliothèque de calcul GPS réutilisée par plusieurs applications | Bibliothèque autonome si réutilisation démontrée | Contrat et tests indépendants ; pas nécessairement un service réseau |

Ces exemples illustrent la méthode ; ils ne préjugent pas des décisions de réalisation de projets futurs.

## 8. Livrable de qualification

La note préalable à la réalisation contient, au minimum :

- besoin et périmètre ;
- classification et justification ;
- dépôts concernés et responsabilités ;
- solutions existantes étudiées ;
- composants et licences ;
- dépendances et environnements ;
- contrat d'intégration éventuel ;
- sécurité, permissions et données ;
- tests et critères d'acceptation ;
- décisions à faire valider et jalons proposés.
