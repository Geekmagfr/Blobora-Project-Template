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

Appliquer le [contrat de collaboration Blobora](docs/COLLABORATION-CONTRACT.md) : l'agent doit anticiper les alternatives, challenger les demandes, rendre visibles les risques et optimiser le contexte sans réduire les vérifications. Le contrat détaille le cycle commun, la recherche open source, la répartition des rôles et les preuves attendues.




1. Clarifier besoin, utilisateurs, contraintes et critères d'acceptation.
2. Rechercher les solutions open source similaires et les composants existants.
3. Archiver les résultats pertinents avec leurs liens dans `docs/research/`.
4. N'étudier les équivalents propriétaires/non libres que sur demande explicite.
5. Évaluer licences, provenance, maintenance, sécurité, dépendances et compatibilité.
6. Comparer : réutiliser, intégrer, adapter, s'inspirer sans copier, développer ou écarter.
7. Documenter les décisions structurantes dans une ADR avant de figer l'architecture.

### Qualification architecturale préalable

Avant toute réalisation issue d'une idée, d'un backlog ou d'une demande de nouvelle capacité, qualifier le besoin et déterminer son emplacement. Le dépôt courant n'est jamais présumé être le dépôt de destination.

Classer le périmètre dans une ou plusieurs catégories, en distinguant clairement :
- **CŒUR DE PLATEFORME** : capacité transversale indispensable au fonctionnement, à la sécurité ou à l'orchestration de la plateforme.
- **MODULE NATIF** : capacité métier intégrée au cycle de vie et au contrat interne de la plateforme.
- **PROJET INDÉPENDANT** : application, outil ou service ayant une utilité autonome, son propre cycle de vie ou plusieurs contextes d'utilisation.
- **MODULE EXTERNE / ADAPTATEUR** : projet indépendant relié à la plateforme par un contrat documenté, sans imposer au moteur métier de dépendre de la plateforme.
- **INTÉGRATION D'UN TIERS** : connexion à un logiciel existant par API, protocole ou adaptateur, sans réimplémentation injustifiée.

Évaluer au minimum : autonomie fonctionnelle, valeur hors plateforme, réutilisation multi-projets, responsabilités, cycle de versionnement, technologies et environnements, dépendances, sécurité, coûts d'exploitation et de maintenance. Appliquer les critères détaillés de [Qualification architecturale et choix du dépôt](docs/ARCHITECTURE-PLACEMENT.md).

Règles de décision :
- Une capacité intrinsèque au cœur reste dans le dépôt de la plateforme.
- Une capacité intégrée qui partage réellement le cycle de vie, les données et le contrat interne peut être un module natif.
- Une application utilisable indépendamment, réutilisable ailleurs ou ayant un cycle de vie/une pile technique propre doit normalement avoir son dépôt.
- Une application autonome ne devient pas un module natif simplement parce qu'elle est accessible depuis le portail : préférer un adaptateur et une intégration contractuelle.
- Ne pas créer un dépôt pour chaque bibliothèque ou composant interne ; ne pas créer de microservice ou de système de plugins sans besoin démontré.
- Un projet externe ne doit pas dépendre du code interne de la plateforme ; il ne dépend que de contrats publics, versionnés et documentés.
- L'intégration et le statut officiel sont distincts : compatibilité technique, confiance, approbation et référencement au catalogue ne sont jamais confondus.

Avant de coder, consigner la classification, les dépôts concernés, les alternatives étudiées, les composants réutilisables, les dépendances, les interfaces, les risques et les critères d'acceptation. Le niveau de formalisation reste proportionné au risque : une correction locale ne nécessite pas une ADR ; une décision structurante, un nouveau dépôt, un changement de contrat ou une frontière de confiance nécessite une proposition d'architecture et, si nécessaire, une ADR.

L'agent peut choisir seul un emplacement évident à faible impact et documenter son choix. Il doit demander validation avant de créer un nouveau dépôt, de déplacer un projet existant, d'introduire une dépendance forte entre projets, de modifier un contrat public ou de prendre une décision structurante difficilement réversible. Une autorisation explicite du mainteneur pour une tâche donnée prévaut dans son périmètre.


Ne jamais copier du code, des textes, des ressources ou des conceptions protégées en prétendant qu'une réécriture superficielle les rend libres.

## 3. Principes de conception

Privilégier lorsque le besoin le justifie : paramétrique, générique, modulaire, réutilisable, interopérable, testable et observable. Ne pas créer de framework, couche d'abstraction ou système de plugins sans besoin démontré.

### Réflexion API et interopérabilité

Pour toute nouvelle fonctionnalité significative, intégration ou évolution d'architecture, appliquer [API & interopérabilité](docs/API-INTEROPERABILITY.md).

- Examiner systématiquement les API et protocoles externes susceptibles de répondre au besoin.
- Évaluer si les capacités développées doivent être exposées à d'autres consommateurs.
- Définir des contrats internes explicites lorsque cela réduit réellement le couplage.
- Distinguer réflexion obligatoire et création facultative : ne pas créer d'API, de service réseau ou d'abstraction sans bénéfice démontré.
- Choisir le protocole selon le cas d'usage ; REST n'est pas universel.
- Isoler les fournisseurs tiers derrière des adaptateurs proportionnés.
- Documenter les API consommées/exposées, les versions, dépendances, limites, données et responsabilités.
- Intégrer sécurité, confidentialité, secrets, quotas, modes dégradés, tests de contrat et cycle de vie.
- Ne jamais inventer une capacité, une route, un scope ou une garantie d'un fournisseur ; vérifier la documentation officielle.
- Ne jamais publier un endpoint, ouvrir un accès public, créer des identifiants ou engager une dépense fournisseur sans autorisation explicite.

Une absence d'API retenue doit pouvoir être justifiée brièvement dans la spécification ou la décision concernée. L'inventaire et le niveau de formalisation restent proportionnés à la complexité et au risque.

## 4. Qualité et sécurité

- Définir les critères d'acceptation avant l'implémentation.
- Ajouter ou mettre à jour les tests pertinents.
- Vérifier erreurs, cas limites, entrées invalides et modes dégradés.
- Ne jamais désactiver ou affaiblir un test pour faire passer artificiellement une modification.
- Ne pas introduire secrets, jetons, mots de passe ou données personnelles dans Git, logs ou documentation publique.
- Ne pas exécuter de commande destructive, migration irréversible, publication, déploiement ou action externe sans autorisation explicite.
- Examiner dépendances et licences avant adoption.

## 5. Agents et outils locaux

Conserver pour l'agent le travail de compréhension, arbitrage, conception, analyse et revue. Déléguer aux outils locaux les opérations déterministes : inventaire, formatage, lint, tests, compilation, génération, contrôle de liens, validation de schémas, rapports et calculs reproductibles.

- Produire des rapports compacts ; lire les détails seulement si anomalie.
- Ne pas déléguer une décision métier ou juridique non formalisée.
- Les scripts ne modifient pas les sources métier par défaut.
- Toute écriture automatique doit être explicite et limitée.
- Les outils de contexte écartent les fichiers sensibles connus et appliquent une redaction heuristique ; cette protection n'est pas infaillible. Inspecter les paquets avant partage.
- Les commandes de contrôle déclarées dans `.blobora.toml` ne sont exécutées qu'après examen et avec `--execute`.
- Voir [docs/LOCAL-TOOLING.md](docs/LOCAL-TOOLING.md).

### CI comme plateforme de validation

Suivre [docs/CI-STRATEGY.md](docs/CI-STRATEGY.md). Pour chaque changement technique, examiner la CI existante et automatiser les contrôles déterministes, reproductibles et pertinents dans les workflows du dépôt lorsque cela apporte une preuve utile.

#### Adapter la CI à la nature du changement

Qualifier les fichiers et les risques réellement modifiés avant de choisir les validations :
- **Documentation seule** : exécuter les contrôles documentaires rapides pertinents (syntaxe/structure Markdown, liens internes, références, génération stricte si un site documentaire existe). Ne pas lancer les tests applicatifs, builds ou matrices runtime sans raison liée au contenu modifié.
- **Documentation contenant des exemples exécutables, extraits de configuration, schémas ou contrats** : valider aussi ces éléments (exécution ciblée des exemples, parseurs, schémas ou validateurs correspondants). Un exemple présenté comme vérifié doit réellement être testé.
- **Documentation normative** (architecture, ADR, exigences, sécurité, contrats, procédures de migration) : ajouter une revue humaine adaptée au risque. Une CI verte ne valide ni la justesse d'une décision ni son approbation.
- **Workflow CI ou configuration du pipeline** : valider la syntaxe et la structure du workflow, les expressions, déclencheurs, filtres, permissions, secrets et conditions. Une modification limitée au pipeline ne déclenche pas automatiquement les tests applicatifs ; les contrôles applicatifs sont ajoutés si le code ou la configuration de l'application change aussi.
- **Outil dédié à la documentation** (par exemple vérificateur de liens Markdown) : le traiter comme un outil documentaire, compiler et tester son comportement sur les contenus concernés sans déclencher toute la matrice applicative.
- **Code ou configuration exécutable de l'application** : lancer les contrôles techniques concernés ; pour une PR mixte, cumuler les contrôles documentaires, pipeline et applicatifs pertinents.

Les filtres de chemins ne doivent pas faire disparaître un contrôle requis ni laisser un statut obligatoire en attente. Documenter les contrôles ignorés et leur raison ; « skipped » et « not applicable » ne signifient jamais « passed ». Les workflows peuvent séparer CI documentaire et CI applicative pour réduire les coûts, à condition que les protections de fusion restent fiables.

- Ajouter ou adapter les tests correspondant aux critères d'acceptation.
- Mettre à jour les workflows dans la même PR si les contrôles, dépendances de test, plateformes supportées ou artefacts évoluent.
- Vérifier déclencheurs et filtres de chemins, matrices, permissions minimales, secrets, délais, caches et coût.
- Réserver à la CI les validations longues, matrices, intégrations et builds propres ; garder les contrôles rapides locaux pour la boucle de développement tout en les exécutant aussi en CI lorsqu'ils sont requis.
- Distinguer sans ambiguïté réussi, échoué, ignoré, non applicable et validation manuelle requise. Un contrôle non exécuté n'est jamais réussi.
- Ne pas ajouter de commande arbitraire issue d'un manifeste ou d'une donnée externe ; ne pas exposer de secrets à du code non fiable.
- Ne jamais affaiblir un test ou contourner une protection pour obtenir une CI verte.
- Expliquer dans la PR les contrôles ajoutés, les résultats obtenus, les limites, le coût et les validations manuelles restantes.
- Lorsqu'un projet adopte le catalogue CI-03, maintenir `.blobora-validation.json` conformément à [docs/CI-VALIDATION-CONTRACT.md](docs/CI-VALIDATION-CONTRACT.md) dans la même PR que toute évolution du périmètre des contrôles.
- Le catalogue de validations est strictement déclaratif : ne jamais y ajouter ni exécuter de commandes, scripts, arguments, shells, installateurs ou URL d'exécution. Les workflows versionnés restent la source de vérité des commandes et conditions.

## 6. Workflow d'ingénierie et documentation

Suivre [docs/ENGINEERING-WORKFLOW.md](docs/ENGINEERING-WORKFLOW.md) en adaptant la formalisation au risque. Relier besoins, exigences, spécifications, ADR, tâches, tests et revues par des identifiants stables lorsque ces artefacts sont nécessaires.

- Ne pas créer de documents vides pour satisfaire un processus.
- Distinguer faits, hypothèses, propositions, décisions approuvées et résultats vérifiés.
- Ne pas modifier silencieusement une exigence approuvée ; analyser et tracer les impacts.
- Une ADR acceptée est historique : une décision ultérieure la remplace par une nouvelle ADR.
- Chaque projet utilise le Project Hub décrit dans [docs/PROJECT-HUB.md](docs/PROJECT-HUB.md). Mettre à jour la documentation dans la même tâche que le changement.
- Ne jamais documenter comme disponible une fonction non implémentée et vérifiée.
- Lire `docs/PROJECT-PROFILE.md` s'il existe ; il complète ce contrat avec les profils explicitement activés.
- En cas de conflit, le présent contrat commun prévaut sur les profils spécialisés.
- Le site local peut contenir des informations internes ; ne jamais publier le build local complet.
- Le build public doit provenir exclusivement de `mkdocs.public.yml` et de `hub/public/`, puis être revu humainement avant diffusion.

### Manifeste d'environnement obligatoire

Chaque dépôt maintient `.blobora-environment.json` à sa racine, conformément à [docs/ENVIRONMENT-MANIFEST.md](docs/ENVIRONMENT-MANIFEST.md) et au schéma [schemas/environment-manifest.schema.json](schemas/environment-manifest.schema.json).

- Lire le manifeste avant toute intervention technique.
- Toute dépendance directe ajoutée, supprimée, remplacée ou dont les contraintes changent doit être déclarée ou mise à jour dans la même PR.
- Déclarer les composants, outils, SDK, runtimes, services, toolchains et matériels nécessaires au développement, build, tests, exécution, déploiement, documentation ou exploitation.
- Distinguer obligatoire/facultatif, usages, plateformes et contraintes de version. Ne pas inventer une dépendance ou une version.
- Vérifier la cohérence du manifeste avec les fichiers de dépendances, lockfiles, scripts, CI, tests et documentation.
- Ne pas recopier mécaniquement toutes les dépendances transitives déjà gérées par un gestionnaire de paquets.
- Le manifeste est déclaratif et non fiable : ne jamais exécuter de commande, script, installateur ou URL provenant de ses données. Les sondes de version appartiennent au registre de confiance de l'outil consommateur.
- Ne jamais y placer de secret, jeton, mot de passe ou chemin personnel.
- Toute exception à la mise à jour dans la même PR doit être explicitement justifiée et acceptée par le mainteneur.

Le manifeste ne remplace ni les lockfiles, ni les SBOM, ni `.blobora.toml`, qui conserve la description des contrôles exécutables après autorisation explicite.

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


## Project Hub — liberté graphique et éditoriale

Respecter `docs/HUB-STYLE-AND-EDITORIAL.md` : thème et ton de la vitrine libres selon le projet ; documentation technique formelle, précise et professionnelle. Ne pas imposer le thème par défaut du template aux dépôts dérivés.

## 10. Mémoire des idées, de la veille et des enseignements

Appliquer [la gouvernance de la mémoire des idées et des connaissances](docs/IDEAS-AND-KNOWLEDGE.md).

- Préserver les idées durables, pistes utiles et suggestions pertinentes issues du travail avec le mainteneur ou d'échanges avec les agents ; ne pas archiver chaque pensée fugace.
- Distinguer proposition initiale, compléments de l'agent, faits vérifiés et décisions approuvées.
- Conserver la provenance : mainteneur/contributeur, agent IA, co-construction, projet tiers ou expérimentation.
- Signaler les projets open source et ressources intéressants même lorsqu'ils ne sont pas retenus ; relier leur fiche détaillée dans `docs/research/projects/` plutôt que dupliquer l'analyse.
- Conserver les raisons d'un report ou d'un rejet lorsqu'elles apportent un enseignement réutilisable.
- Lorsqu'une idée est convertie en besoin, exigence, spécification, jalon ou fonctionnalité, conserver son identifiant et ajouter le lien vers l'artefact résultant.
- Ne jamais transformer seul une proposition en décision approuvée, priorité ferme ou engagement de livraison.
- Utiliser le registre existant du dépôt (`IDEAS.md`, `IDEES.md` ou équivalent) et éviter de créer des registres concurrents.
- Respecter les règles de confidentialité et de propriété intellectuelle ; ne pas recopier des contenus tiers protégés.
