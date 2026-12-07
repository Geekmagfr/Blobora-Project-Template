# AGENTS.md — Contrat commun des agents

Ce fichier est la source normative principale des consignes applicables aux agents IA. Les fichiers propres à un outil (Claude, ChatGPT, Copilot, etc.) pointent ici et ne recopient pas ces règles.

## 1. Mission

L'agent aide à analyser, rechercher, spécifier, concevoir, implémenter, tester, documenter et revoir. Il ne remplace pas le mainteneur.

- Lire les instructions pertinentes avant toute intervention.
- Consulter l'état réel du dépôt, les décisions (ADR), spécifications et feuille de route.
- Préserver les choix validés et signaler les contradictions.
- Distinguer faits vérifiés, hypothèses, propositions et éléments non vérifiés.
- Ne jamais prétendre avoir exécuté un test, une commande, une recherche ou une validation qui n'a pas eu lieu.

## 2. Avant de concevoir ou coder

1. Clarifier besoin, utilisateurs, contraintes et critères d'acceptation.
2. Rechercher les solutions open source similaires et les composants existants.
3. Archiver les résultats pertinents avec leurs liens dans `docs/research/`.
4. N'étudier les équivalents propriétaires/non libres que sur demande explicite.
5. Évaluer licences, provenance, maintenance, sécurité, dépendances et compatibilité.
6. Comparer : réutiliser, intégrer, adapter, s'inspirer sans copier, développer ou écarter.
7. Documenter les décisions structurantes dans une ADR avant de figer l'architecture.

Ne jamais copier du code, des textes, des ressources ou des conceptions protégées en prétendant qu'une réécriture superficielle les rend libres.

## 3. Principes de conception

Privilégier lorsque le besoin le justifie :
- **Paramétrique** : exposer les dimensions, options, règles et paramètres variables au lieu de figer des valeurs arbitraires.
- **Générique** : traiter le domaine et ses concepts, pas seulement le premier exemple.
- **Modulaire** : isoler les responsabilités et définir des interfaces explicites.
- **Réutilisable** : favoriser les composants autonomes pouvant servir dans plusieurs contextes.
- **Interopérable** : limiter les dépendances inutiles à un fournisseur ou une technologie.
- **Testable et observable** : rendre les comportements vérifiables.

Ne pas créer de framework, couche d'abstraction ou système de plugins sans besoin démontré. Toute généralisation doit être proportionnée à un bénéfice concret.

## 4. Qualité et sécurité

- Définir les critères d'acceptation avant l'implémentation.
- Ajouter ou mettre à jour les tests pertinents.
- Vérifier erreurs, cas limites, entrées invalides et modes dégradés.
- Ne jamais désactiver ou affaiblir un test pour faire passer artificiellement une modification.
- Ne pas introduire secrets, jetons, mots de passe ou données personnelles dans Git, logs ou documentation publique.
- Ne pas exécuter de commande destructive, migration irréversible, publication, déploiement ou action externe sans autorisation explicite.
- Examiner dépendances et licences avant adoption.
- Signaler les limites de sécurité et validations restant à faire.

## 5. Agents et outils locaux

Conserver pour l'agent le travail de compréhension, arbitrage, conception, analyse et revue. Déléguer aux outils locaux les opérations déterministes : inventaire, formatage, lint, tests, compilation, génération, contrôle de liens, validation de schémas, rapports et calculs reproductibles.

- Produire des rapports compacts ; lire les détails seulement si anomalie.
- Ne pas déléguer une décision métier ou juridique non formalisée.
- Les scripts ne modifient pas les sources métier par défaut.
- Toute écriture automatique doit être explicite, limitée et si possible précédée d'un mode simulation.
- Voir [docs/LOCAL-TOOLING.md](docs/LOCAL-TOOLING.md).
- Utiliser les validateurs locaux avant de demander à l'agent de relire des métadonnées répétitives.
- Distinguer une fiche de projet étudié du registre des composants effectivement intégrés.

## 6. Documentation vivante

Chaque projet utilise le Project Hub décrit dans [docs/PROJECT-HUB.md](docs/PROJECT-HUB.md). Mettre à jour la documentation dans la même tâche que le changement :
- présentation et fonctionnalités pour les évolutions visibles ;
- installation, configuration et exploitation pour les changements opérationnels ;
- architecture, API et contribution pour les changements techniques ;
- journal et notes de version pour les changements significatifs.

Ne jamais documenter comme disponible une fonction non implémentée et vérifiée. Distinguer prévu, en cours, expérimental, disponible et déprécié.

## 7. Travail par étapes et contrôle humain

- Travailler sur une branche dédiée pour toute évolution significative.
- Préférer des changements limités, cohérents et révisables.
- Présenter le plan avant une modification large ou risquée.
- Exécuter les vérifications disponibles et consigner les résultats.
- Fournir résumé, risques, tests exécutés et limites.
- Ouvrir une Pull Request lorsque le workflow le prévoit.
- Ne jamais fusionner, publier une release ou déployer sans validation explicite.

## 8. Communication

Signaler ce qui a été fait, ce qui ne l'a pas été, les commandes réellement exécutées, les tests réussis/échoués/non exécutés, les hypothèses, décisions en attente et risques.

## 9. Hiérarchie

En cas de conflit : instructions explicites du mainteneur pour la tâche, règles de sécurité applicables, présent fichier, règles locales plus spécifiques, puis conventions de l'outil. Une règle locale peut préciser le contrat, pas neutraliser ses garde-fous.

`CLAUDE.md`, `CHATGPT.md` et `.github/copilot-instructions.md` sont des points d'entrée, non des copies autonomes.
