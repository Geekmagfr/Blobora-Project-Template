# CI-04 — Audit transversal et plan de consolidation

Date : 2026-12-09. Statut : état des lieux vérifié sur GitHub ; architecture et plan proposés à la revue du mainteneur. Prolonge [CI-01](CI-STRATEGY.md), [CI-03](CI-VALIDATION-CONTRACT.md) et T9. Ne remplace pas le catalogue déclaratif ni les workflows.

## 1. Périmètre et méthode

Inventaire des dépôts accessibles Geekmagfr, lecture intégrale des workflows de main, échantillon des 20 dernières exécutions par dépôt (ou toutes si moins de 20), inspection des jobs de Local Manager run 48065048936. Les chiffres sont un instantané, pas des statistiques exhaustives ni des minutes facturées. Blocky-SR et Blobora-Gaming sont exclus, conformément à leur autonomie. Le laboratoire test-cicd est inclus, mais n'est pas encore un service opérationnel.

| Dépôt | Workflows présents | Runs historiques API | Échantillon (succès/échec/annulé/en cours) |
|---|---:|---:|---|
| Blobora-Portal | 2 | 494 | 13/0/3/4 |
| Blobora-Project-Template | 5 | 365 | 20/0/0/0 |
| Blobora-Local-Manager | 1 | 142 | 7/10/3/0 |
| Blobora-Automotive | 1 | 6 | 6/0/0/0 |
| Blobora-Slot-Racing | 1 | 7 | 7/0/0/0 |
| test-cicd | 0 | 0 | 0/0/0/0 |

Sources : [Portal](https://github.com/Geekmagfr/Blobora-Portal/actions), [Template](https://github.com/Geekmagfr/Blobora-Project-Template/actions), [Local Manager](https://github.com/Geekmagfr/Blobora-Local-Manager/actions), [Automotive](https://github.com/Geekmagfr/Blobora-Automotive/actions), [Slot Racing](https://github.com/Geekmagfr/Blobora-Slot-Racing/actions), [laboratoire](https://github.com/Geekmagfr/test-cicd).

## 2. Constats et actions

| ID | Fait vérifié / risque | Action proposée |
|---|---|---|
| A01 | Quatre jobs de qualification proches dans Portal, Local Manager et T2/T4 Template. Les classifications diffèrent (notamment les fichiers docs et dépendances du Hub). | Un classificateur portable, avec profils déclaratifs non exécutables et tests par projet. |
| A02 | Automotive et Slot Racing ont un project-hub.yml byte-identique (blob c27a045beb1e9a4f15e619ebb0d8f3c61e5e9dbb). | Pilote de mutualisation du contrôle Hub ; conserver les interfaces de jobs et les protections. |
| A03 | Dans l'échantillon, 1 push Portal, 6 pushes de workflow Template et 2 pushes Local Manager ont aussi une PR du même workflow sur le même SHA. | Mesurer les minutes de jobs réellement doublés ; tester PR + push main, sans supprimer les validations de branches nécessaires. |
| A04 | Portal lance PHP 8.2/8.4 avec MariaDB, audit, style, analyse et tests, recette Nextcloud, plugin WordPress PHP 7.4 et tests stack. | Préserver la couverture ; mesurer les jobs séparément, distinguer checks indépendants de version et tests de compatibilité. |
| A05 | T2 et T4 Template peuvent tous deux exécuter unittest discover ; T9 réexécute les builds MkDocs/Zensical sur push et PR. | Dédupliquer seulement les preuves réellement équivalentes ; conserver OSV et Betterleaks. Evaluer le calendrier expérimental Zensical. |
| A06 | Local Manager : dix échecs récents, plusieurs runs d'environ 15 minutes. Le [run inspecté](https://github.com/Geekmagfr/Blobora-Local-Manager/actions/runs/48065048936) présente des jobs Linux réussis et deux jobs macOS annulés. | Diagnostiquer files d'attente, démarrage, annulation et délais macOS avant de changer la matrice ; aucune preuve de cause racine à ce stade. |
| A07 | Les validateurs YAML Ruby existants ne contrôlent pas toute la sémantique Actions. Les workflows de Hub ont des filtres au niveau événement. | Evaluer actionlint ; inventorier les checks requis avant toute modification des filtres. |
| A08 | Les classificateurs utilisent git diff --name-only sans délimitation NUL et comparent les extrémités ; les chemins inconnus, renommages, refs indisponibles et erreurs Git demandent une politique explicite. | Tests couvrant noms atypiques, suppressions, renommages, divergence, refs manquantes, dispatch et nouveaux commits. En cas d'incertitude, validation complète ou échec explicite, jamais succès silencieux. |
| A09 | Local Manager possède déjà .blobora-validation.json et un outil github_actions_evidence testé en CI. | Etendre les consommateurs existants, ne pas inventer un deuxième catalogue. |
| A10 | Portal publie les archives et un catalogue non signé ; le mainteneur signe ensuite localement. | Garder cette frontière humaine ; expérimenter un build de release sans droits de publication. |

## 3. Architecture proposée (réversible)

Qualification : capacité d'infrastructure multi-projets, distincte du coeur Portal. Maintenir les normes dans Project Template, les expérimentations fournisseur/matériel dans test-cicd, les workflows métiers dans chaque dépôt et le rapprochement des preuves dans Local Manager. Pas de nouveau dépôt ni de service réseau avant démonstration du bénéfice et décision du mainteneur. Le futur outil commun peut prolonger le CLI existant plutôt que créer blobora-check en doublon.

Les scripts de contrôle versionnés doivent rester exécutables localement, sous GitHub Actions et sous Forgejo Actions lorsque leur compatibilité a été démontrée. Préférer des adaptateurs minces et des versions immuables révisées ; ne pas dépendre de main dans les projets consommateurs. Les actions réutilisables GitHub ne sont pas présumées portables vers Forgejo. Les contrats restent déclaratifs : aucune commande provenant d'un manifeste ou d'une donnée non fiable.

### Preuves compactes pour l'IA

Réutiliser CI-03 : résultat lié au SHA exact, workflow, job, tentative, état, durée, source de preuve et lien de diagnostic. Etendre par proposition versionnée (sans modifier v1 à ce stade) : distinction cancelled/unknown, résumé d'échec borné et expurgé, raison d'omission, métriques de temps de file et d'exécution. Markdown humain et JSON machine-readable ; JUnit et SARIF quand les outils les produisent nativement. Les logs complets restent consultables, pas injectés par défaut dans le contexte IA. Aucune valeur inconnue n'est assimilée à un succès. Ne jamais transmettre des secrets, données personnelles ou chaînes d'instructions non fiables à un agent comme des consignes.

## 4. Mesures et garde-fous

Baseline : SHA, événement, durée murale, durée cumulée des jobs, attente, état, jobs effectivement exécutés, cache hit/miss lorsque disponible, artefacts et taille ; mesurer séparément les coûts hébergés et les tokens effectivement observés (pas de conversion arbitraire minutes -> tokens). Comparer au moins 10 répétitions comparables par scénario si possible : documentation, workflow, code, PR mixte, branche principale, échec et release à blanc ; conserver médiane et p95 avec taille d'échantillon, distinguer cache chaud/froid. Objectif initial expérimental : réduire d'au moins 20 % les durées cumulées des jobs redondants sur scénarios identiques sans perte de contrôle ; aucun gain n'est encore revendiqué.

Contrôle requis stable et agrégé qui échoue si qualification échoue ou check applicable échoue/est absent ; skipped justifié distinct de passed. Vérifier les règles de protection avant modification. Actions et dépendances épinglées à références vérifiées ; permissions minimales, pas de secrets sur code non fiable, pas de pull_request_target exécutant du code de PR. Les PR externes ne tournent pas sur le Mac personnel. Aucun déploiement, publication, fusion automatique ni changement de protection dans cette phase.

## 5. Forgejo et Mac Mini M4

Respecter la décision du [laboratoire](https://github.com/Geekmagfr/test-cicd) : Forgejo cible de référence locale et miroir GitHub unidirectionnel, migration graduelle ; GitHub reste la forge active jusqu'à preuve de faisabilité. Mesurer un seul runner Linux ARM64 isolé au départ ; capacité de 16 Go partagée avec les autres services, SSD interne pour workspace/cache et HDD USB pour données persistantes/archives. Tester cache froid/chaud, I/O, mémoire, redémarrage, indisponibilité, restauration et parité des tests. Pas de montage du répertoire personnel, de socket de moteur privilégié accessible au job, ni de jeton miroir dans le runner. Aucun service local n'a été testé ici.

## 6. Feuille de route et critères de sortie

| Lot | Livrable | Critère de sortie |
|---|---|---|
| CI-04.1 | Audit et baseline | Inventaire versionné, limites et métriques définies, approbation du plan |
| CI-04.2 | Qualification portable + tests | Cas A08 couverts, aucune régression de couverture, tests du classificateur |
| CI-04.3 | Pilote Hub mutualisé | Comparaison sorties et états sur Automotive puis Slot Racing, rollback documenté |
| CI-04.4 | Déduplication et checks stables | Protections contrôlées, aucun check requis en attente, mesures avant/après |
| CI-04.5 | Rapports pour agents / Local Manager | Contrat de preuve proposé, test absence/annulation/échec et redaction |
| CI-04.6 | Forgejo lab | Parité GitHub/Forgejo sur Linux ARM64 réel, isolation et sauvegarde testées |
| CI-04.7 | Portal et autres dépôts | Adoption graduelle, matrice préservée, report des risques et mesures |
| CI-04.8 | Maintenance et livraison | Coordination T9, build à blanc, inventaire SBOM, aucune signature ou publication automatique |

Chaque lot passe par PR distincte, tests reproductibles et revue. La CI verte ne vaut ni validation matérielle ni autorisation de fusion.

## 7. Veille et décisions

Voir [registre de veille CI](research/reports/2026-12-09-ci-transversal.md). L'adoption d'un outil, le changement de forge active et la création éventuelle d'un dépôt dédié feront l'objet d'une décision explicite après expérimentation.
