# Workflow d'ingénierie

Ce document décrit comment transformer une idée en changement vérifiable, de façon reproductible quel que soit le domaine du projet. Il complète [WORKFLOW.md](WORKFLOW.md) : le présent document détaille les artefacts et leur articulation ; WORKFLOW décrit le cycle général de livraison.

## 1. Chaîne de traçabilité

`Besoin → Exigences → Spécification → Architecture/ADR → Tâches → Implémentation → Vérifications → Revue → Livraison`

Chaque changement doit pouvoir être relié à son besoin et à ses critères d'acceptation. Le niveau de formalisation est proportionné au risque et à la complexité : une correction minime peut utiliser une issue et quelques tests ; une fonction structurante mérite des documents dédiés.

## 2. Les artefacts

| Artefact | Question à laquelle il répond | Modèle |
|---|---|---|
| Besoin | Pourquoi et pour qui ? | [NEED.md](engineering/templates/NEED.md) |
| Exigences | Qu'est-ce qui doit être vrai ? | [REQUIREMENTS.md](engineering/templates/REQUIREMENTS.md) |
| Spécification | Comment le comportement est-il décrit du point de vue du système ? | [SPECIFICATION.md](engineering/templates/SPECIFICATION.md) |
| ADR | Pourquoi cette décision plutôt qu'une autre ? | [ADR.md](engineering/templates/ADR.md) |
| Plan de tâches | Dans quel ordre réaliser et vérifier ? | [TASK-PLAN.md](engineering/templates/TASK-PLAN.md) |
| Stratégie de tests | Comment démontrer la qualité attendue ? | [TEST-STRATEGY.md](engineering/templates/TEST-STRATEGY.md) |
| Revue | Quels risques et critères vérifier avant livraison ? | [REVIEW.md](engineering/templates/REVIEW.md) |

Ces documents ne sont pas tous obligatoires pour chaque ticket. Leur nécessité est décidée selon le risque, l'impact, l'incertitude et le coût de réversibilité.

## 3. Identifiants et traçabilité

Utiliser des identifiants stables, uniques dans le projet :
- Besoins : `NEED-001`
- Exigences : `REQ-001`
- Spécifications : `SPEC-001`
- Décisions : `ADR-001`
- Tâches : `TASK-001`
- Tests : `TEST-001`

Ne pas réattribuer un identifiant supprimé à un autre sujet. Un identifiant reste stable lorsque le titre évolue. Les liens relatifs entre documents sont préférables aux copies de contenu.

Une exigence doit avoir une formulation vérifiable, une priorité et au moins un moyen de vérification. Les critères d'acceptation décrivent des résultats observables, pas des intentions vagues.

## 4. Cycle détaillé

### A. Comprendre le besoin
Décrire utilisateurs/acteurs, problème actuel, contexte, objectifs, résultats attendus, contraintes et hors-périmètre. Séparer faits établis, hypothèses et questions ouvertes. Ne pas préjuger de la solution.

### B bis. Qualifier l'architecture et le dépôt

Avant de figer les exigences techniques ou de coder, appliquer [la grille de qualification architecturale](ARCHITECTURE-PLACEMENT.md). Déterminer si le besoin relève du cœur de plateforme, d'un module natif, d'un projet indépendant, d'un module externe/adaptateur ou de l'intégration d'un tiers. Rechercher les dépôts et contrats déjà existants avant d'en créer un nouveau.

La proposition identifie les responsabilités, l'autonomie hors plateforme, les usages multi-projets, le cycle de vie, les dépendances, les frontières de sécurité, les dépôts concernés et le mode d'intégration. Une application indépendante reste indépendante même si elle est lancée depuis la plateforme. Ne pas dupliquer un manifeste, une API ou un mécanisme d'installation déjà existant.

Pour un choix structurant, un nouveau dépôt, une migration ou une évolution de contrat, consigner les options et conséquences dans une ADR et obtenir l'accord du mainteneur avant engagement. Pour un choix évident et réversible, l'agent peut poursuivre après avoir documenté sa justification. La formalisation est proportionnée au risque.

### B. Formaliser les exigences
Identifier exigences fonctionnelles et non fonctionnelles : performance, sécurité, confidentialité, accessibilité, fiabilité, compatibilité, maintenabilité, contraintes physiques, réglementaires ou de fabrication selon le domaine. Définir priorité et vérification. Éviter les exigences redondantes ou non testables.

### C. Spécifier le comportement
Décrire scénarios nominaux, variantes, erreurs, états, entrées/sorties, interfaces, règles métier, unités, limites, tolérances et modes dégradés pertinents. Pour un produit physique/CAO, inclure références, matériaux, tolérances, assemblage, sécurité et méthode de mesure lorsque nécessaires. Pour du logiciel, inclure contrats d'API, données, permissions, états et compatibilité.

### D. Concevoir et décider
Étudier les solutions existantes et les composants réutilisables selon T1. Évaluer les options et consigner les décisions structurantes en ADR : contexte, alternatives, décision, conséquences, risques et statut. Une ADR ne doit pas servir à habiller après coup un choix déjà imposé.

### E. Planifier
Décomposer en tâches petites et vérifiables, avec dépendances, livrables, fichiers/zones probables, tests, risques et critères de fin. Ne pas estimer une précision fictive. Identifier les tâches pouvant être exécutées en parallèle sans conflit.

### F. Implémenter et vérifier
Travailler par incréments. Mettre à jour exigences, spécifications, ADR et documentation lorsque le comportement ou les décisions changent. Exécuter les contrôles déterministes localement avec T2 ; l'agent analyse les résultats et les cas qui exigent un jugement.

### G. Revoir et livrer
Vérifier traçabilité, sécurité, licences, régressions, documentation, tests, ergonomie et limites. La PR présente les preuves réellement obtenues et les éléments non vérifiés. La fusion reste humaine.

## 5. Gestion des changements

Toute évolution d'exigence après validation doit être signalée. Évaluer ses impacts sur spécifications, architecture, tâches, tests, documentation, coûts et compatibilité. Ne pas modifier silencieusement les critères d'acceptation pour faire passer une implémentation.

Les exigences obsolètes sont marquées remplacées/retirées et reliées à leur successeur ou à la décision correspondante ; elles ne sont pas effacées de l'historique sans raison.

## 6. Proportionnalité

| Niveau | Exemple | Formalisation minimale |
|---|---|---|
| Faible | Correction isolée, faible risque | Besoin dans l'issue, critères d'acceptation, tests et revue |
| Moyen | Fonction ou module nouveau | Besoin, exigences, spécification ciblée, plan de tâches, stratégie de tests |
| Élevé | Architecture, sécurité, données, mécanique/électronique à risque, migration ou rupture de compatibilité | Artefacts pertinents complets, ADR, analyse de risques, plan de validation et revue approfondie |

Le niveau est choisi et justifié par l'agent, puis confirmé par le mainteneur si l'impact est élevé.

## 7. Règle de vérité

Un document est une intention ou une description, pas une preuve d'implémentation. Marquer explicitement les états : proposé, approuvé, en cours, vérifié, accepté, remplacé. Une fonction n'est annoncée comme disponible que si elle est implémentée et vérifiée.
