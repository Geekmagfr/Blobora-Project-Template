# Sécurité et cycle de vie des composants

## Objectif
Maintenir chaque projet Blobora sûr, traçable et compatible dans le temps, sans transformer la transparence open source en divulgation inutile de détails opérationnels. Cette politique complète `CI-STRATEGY.md`, `ECOSYSTEM-AUDITS.md` et `LICENSING.md`.

## Inventaire et SBOM
Chaque projet doit pouvoir établir, pour une version donnée, les dépendances directes et transitives (y compris développement et options), les composants copiés/embarqués identifiables, runtimes, frameworks et outils indispensables, versions résolues, gestionnaires, lockfiles, provenance, licences et périmètre d'utilisation. Les éléments inconnus ou non analysés restent explicitement inconnus.

Produire une SBOM CycloneDX ou SPDX par artefact livré, ou documenter pourquoi le format n'est pas adapté. Conserver date, outil/version, commit ou artefact, périmètre et limites de couverture.

## Contrôles de sécurité
Les contrôles couvrent selon l'écosystème les vulnérabilités connues directes et transitives, les composants abandonnés ou en fin de vie, les secrets/configurations dangereuses, la provenance et l'intégrité, ainsi que les runtimes et images de déploiement.

Distinguer au minimum les niveaux critique, élevé, modéré, faible, inconnu et non applicable. La sévérité d'un scanner ne suffit pas : qualifier l'exploitabilité, l'exposition, les correctifs disponibles et le risque résiduel. Exécuter les contrôles en CI et/ou dans un environnement de maintenance contrôlé. Les rapports indiquent leur date et le commit/artefact analysé.

## Compatibilité et dette de dépréciation
Déclarer les versions minimales et supportées des runtimes et plateformes et maintenir une matrice adaptée aux environnements réellement promis.

À chaque nouvelle version pertinente d'un runtime :
1. évaluer le support et les changements incompatibles ;
2. exécuter tests et analyses statiques sur la matrice cible ;
3. détecter API, fonctions, options et syntaxes dépréciées ou retirées ;
4. créer des tâches de migration traçables avec remplacement recommandé ;
5. corriger les usages avant fin de support ou retrait annoncé ;
6. documenter les exceptions temporaires, leur justification et leur date de réexamen.

Aucune mise à niveau majeure, migration de données ou modification de comportement n'est appliquée automatiquement en production. Une revue et une validation explicites du mainteneur sont nécessaires.

## Gouvernance
- Les agents et la CI détectent, regroupent, documentent et proposent.
- Le mainteneur décide des versions cibles, migrations, exceptions et mises en production.
- Toute mise à jour est accompagnée des tests de non-régression, compatibilité et migration pertinents.
- Les dépendances directes sont déclarées dans les manifestes ; les transitives sont obtenues depuis les lockfiles et les outils SBOM, pas maintenues manuellement.
- Un scanner échoué ou une couverture partielle ne peut pas produire un statut « sain ».

## Transparence publique et informations internes
La page publique « À propos » peut afficher noms des projets, auteurs/organisations, licences, liens officiels et nature générale de leur utilisation. Elle n'affiche pas par défaut versions exactes, chemins d'exécution, dépendances transitives, rapports de vulnérabilités, détails d'infrastructure ou vulnérabilités non corrigées. Les obligations légales de licence et de redistribution restent prioritaires.

Les inventaires complets et rapports détaillés restent accessibles aux mainteneurs et administrateurs autorisés.

## Exigences de validation
Une livraison n'est considérée comme contrôlée que si l'inventaire/SBOM correspond à l'artefact, les contrôles de vulnérabilités ont été exécutés, les limites sont visibles, les versions de runtime supportées sont testées, les dépréciations sont corrigées ou font l'objet d'une exception, et les rapports sont liés au commit/artefact. Les changements de dépendances et de runtime sont revus par un humain.

Ce document définit une politique ; il ne rend pas à lui seul ces contrôles disponibles. Chaque dépôt doit les implémenter dans ses workflows et outils adaptés.


## Maintenance continue et amélioration technologique

La maintenance ne se limite pas à corriger les vulnérabilités. Elle doit préserver la capacité du projet à évoluer, rester compatible, exploiter les optimisations pertinentes et éviter l'obsolescence.

### Veille et amélioration
- Suivre les évolutions pertinentes des langages, runtimes, frameworks, dépendances, navigateurs, standards et plateformes de déploiement.
- Identifier les nouveautés susceptibles d'apporter un bénéfice mesurable : performances, sécurité, accessibilité, sobriété, ergonomie, maintenabilité ou nouvelles capacités (par exemple accélération GPU via WebGPU lorsque le cas d'usage et le support navigateur le justifient).
- Tenir un radar technologique avec statut : à surveiller, à évaluer, expérimentation, adoption, rejet ou report.
- Toute proposition d'adoption comporte un cas d'usage, un bénéfice attendu, la compatibilité, les coûts de migration, les risques, les solutions de repli et, si pertinent, un prototype comparatif.
- Ne pas adopter une technologie uniquement parce qu'elle est récente. Mesurer le bénéfice réel et préserver une amélioration progressive / dégradation élégante pour les environnements non compatibles.

### Automatisation graduée
Les projets doivent privilégier l'automatisation utile, avec des droits et garde-fous proportionnés au risque :

1. **Surveillance automatique** : veille des avis de sécurité, versions, fins de support et évolutions des plateformes.
2. **Analyse automatique** : scans, tests, matrices de compatibilité, détection de dépréciations, benchmarks et analyse des changements.
3. **Préparation automatique** : génération de branches ou pull requests de mise à jour, correctifs mécaniques, rapports de migration et propositions de modernisation.
4. **Validation automatique** : tests, linters, analyse statique, tests de sécurité, non-régression, tests de performance et vérification de licences.
5. **Application automatique encadrée** : autorisable par politique pour les mises à jour à faible risque, réversibles et couvertes par des tests fiables. Les changements majeurs, migrations de données, changements d'architecture et opérations de production restent soumis à une approbation explicite.

Chaque dépôt déclare les catégories d'automatisation autorisées. Les exceptions, échecs, résultats incomplets et actions automatisées sont traçables. Un agent ne peut pas approuver seul ses propres changements ni désactiver les contrôles qui les évaluent.

### Continuité de maintenance
La responsabilité est portée par le projet et son processus de contribution, pas par une personne unique. Les mainteneurs humains conservent la gouvernance et les arbitrages, tandis que CI, bots et agents peuvent assurer la surveillance, le triage, la préparation des PR et les corrections sûres. Les procédures, accès et décisions doivent permettre une reprise par un autre mainteneur.
