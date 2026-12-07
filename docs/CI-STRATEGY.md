# CI-01 — Stratégie de validation continue

## 1. Objectif

La CI est la plateforme de validation automatisée commune des projets Blobora. Elle complète les contrôles locaux et la revue humaine ; elle ne remplace ni le jugement de l'agent ni la décision du mainteneur.

La stratégie est indépendante du langage, du fournisseur CI et du moteur d'exécution. GitHub Actions est le fournisseur de référence actuel du template, sans rendre obligatoire un outil spécifique à tous les projets.

## 2. Principes

- Automatiser les contrôles déterministes, reproductibles, bornés et pertinents pour le projet.
- Garder localement les contrôles très rapides utiles à la boucle de développement ; les exécuter aussi en CI lorsqu'ils constituent une exigence de qualité.
- Utiliser la CI pour les matrices de versions/plateformes, tests d'intégration, builds propres, audits et validations qui ne doivent pas dépendre de la machine du développeur.
- Ne pas transférer à la CI les décisions métier, arbitrages de conception, validations juridiques ou essais physiques nécessitant un jugement humain.
- Ne jamais déclarer réussi un contrôle ignoré, non exécuté ou simulé.
- Adapter la profondeur et le coût des contrôles au risque, à la portée du changement et au temps d'exécution.
- Préserver des résultats lisibles : nom explicite, rapport compact, logs détaillés consultables en cas d'échec.

## 3. Niveaux de validation

| Niveau | Contenu indicatif | Déclenchement recommandé | Statut |
|---|---|---|---|
| PR rapide | syntaxe, formatage, lint, validation schémas, tests unitaires ciblés | chaque PR concernée | bloquant si applicable |
| PR complète | suite de tests, analyse statique, tests d'intégration, build propre, contrôles de sécurité pertinents | chaque PR concernée | bloquant selon critères du projet |
| Compatibilité étendue | matrices de versions, OS, architectures et configurations | PR à impact large, planification ou release candidate | bloquant pour les plateformes promises |
| Livraison | packages, artefacts, installation/mise à niveau en environnement vierge, vérification des artefacts | tags/releases ou workflow manuel autorisé | bloquant avant publication |
| Maintenance | audits dépendances, liens, documentation, dérives de configuration et expiration d'artefacts | planification et déclenchement manuel | suivi avec traitement des alertes |

Un projet peut regrouper plusieurs niveaux dans un workflow ou les séparer. Les déclencheurs par chemins doivent couvrir tous les fichiers qui influencent réellement un contrôle ; éviter qu'une modification pertinente échappe à la CI.

## 4. Catalogue de contrôles à considérer

L'agent évalue leur pertinence et documente les exclusions justifiées :

- **Code** : compilation, syntaxe, formatage, lint, typage, analyse statique, détection de code mort.
- **Tests** : unitaires, régression, intégration, contrats API, erreurs, cas limites et couverture lorsque celle-ci est utile.
- **Compatibilité** : versions minimales et supportées, OS, architectures, navigateurs, runtimes et configurations.
- **Sécurité** : audit des dépendances, analyse statique de sécurité, détection de secrets, permissions des workflows, génération SBOM et vérification de provenance selon le risque.
- **Contrats et données** : JSON Schema, manifestes, migrations, compatibilité ascendante/descendante et formats exportés.
- **Documentation** : liens internes, exemples exécutables, génération/build strict, cohérence des références et séparation contenu public/interne.
- **Livraison** : compilation des packages, installation propre, mise à niveau, désinstallation et vérification des artefacts.
- **Infrastructure** : validation de configuration, santé des services, isolation, persistance, sauvegarde/restauration et tests multi-moteurs lorsque le projet les prend en charge.

La couverture de code est un indicateur, pas une preuve suffisante de qualité. Les seuils ne sont introduits que s'ils sont justifiés et stables.

## 5. Règles de conception des workflows

- Déclencher les contrôles sur les événements nécessaires (pull_request, push, workflow_dispatch, schedule) et filtrer les chemins sans créer d'angle mort.
- Définir explicitement les permissions minimales au niveau workflow/job ; préférer contents: read par défaut.
- Épingler les actions tierces à une version contrôlée ; les SHA complets sont préférables pour les actions sensibles ou dans les dépôts à exigences de sécurité élevées.
- Ne jamais exposer de secrets à du code non fiable provenant d'une pull request externe.
- Ne jamais utiliser pull_request_target pour exécuter le code de la branche contributrice avec des privilèges du dépôt.
- Ne pas exécuter de commande, script, URL ou action arbitraire issue d'un manifeste, d'une issue, d'un commentaire ou d'une entrée utilisateur.
- Définir des délais, éviter les exécutions redondantes et utiliser le cache seulement lorsqu'il est sûr et utile.
- Séparer les jobs indépendants pour permettre leur exécution parallèle, sans multiplier inutilement les matrices coûteuses.
- Conserver les rapports utiles comme artefacts avec une durée de rétention raisonnable ; ne jamais y inclure secrets ou données personnelles.
- Utiliser des runners hébergés standards par défaut. Les runners auto-hébergés ne sont retenus qu'avec un besoin explicite, une isolation et une maintenance maîtrisées.
- Les workflows de validation ne publient, ne déploient et ne fusionnent jamais implicitement.

## 6. Obligations des agents IA

Pour chaque changement technique, l'agent doit :

1. Lire les workflows existants et identifier les contrôles déjà couverts.
2. Ajouter ou adapter les tests automatisés correspondant aux critères d'acceptation.
3. Déterminer quels contrôles sont reproductibles et peuvent être exécutés en CI.
4. Mettre à jour les workflows dans la même PR lorsqu'un nouveau contrôle, une nouvelle dépendance de test, une plateforme supportée ou un artefact de livraison le nécessite.
5. Vérifier les filtres de chemins, versions, permissions, secrets, délais et coûts induits.
6. Exécuter localement les contrôles rapides disponibles, puis laisser la CI exécuter les validations distantes, matrices, intégrations et builds propres.
7. Indiquer dans la PR les contrôles ajoutés, exécutés localement, exécutés en CI, non exécutés et manuels.
8. Ne pas ajouter un contrôle coûteux ou un service tiers sans expliquer son bénéfice, son coût et ses implications de sécurité.
9. Ne jamais affaiblir/supprimer un test, rendre un job non bloquant ou contourner une protection uniquement pour obtenir une CI verte.

Les instructions du dépôt peuvent préciser les commandes et outils propres à son écosystème. Le présent contrat ne prescrit aucune commande arbitraire.

## 7. Manifeste de validation et contrat de résultats

CI-01 n'introduit pas de manifeste exécutable. Les workflows versionnés dans le dépôt restent la source de vérité des commandes et conditions d'exécution. Le manifeste d'environnement décrit les besoins d'environnement, mais n'autorise pas leur exécution.

Une évolution ultérieure pourra définir un manifeste déclaratif des capacités de validation (identifiants de contrôles, catégories, plateformes, niveaux, caractère obligatoire/facultatif et preuves attendues). Il ne devra contenir ni commande shell ni script arbitraire.

Les résultats doivent pouvoir être normalisés autour des états suivants :

- **passed** : contrôle exécuté et réussi ;
- **failed** : contrôle exécuté et échoué ;
- **skipped** : contrôle non exécuté selon une condition explicitement documentée ;
- **not_applicable** : contrôle non pertinent pour ce projet ;
- **manual_required** : validation humaine ou matérielle encore nécessaire.

Un résultat absent ou inconnu n'est jamais assimilé à passed. La forme machine-readable et son schéma seront définis dans un jalon ultérieur après expérimentation sur plusieurs dépôts.

## 8. Validation matérielle et limites

La CI hébergée ne prouve pas automatiquement le comportement sur le matériel réel. Les tests nécessitant un appareil, un véhicule, un Mac Apple Silicon, un périphérique USB, un réseau local ou un environnement physique doivent être identifiés séparément.

Selon le risque, ils peuvent être exécutés sur un runner dédié sécurisé ou rester des validations manuelles. Les simulations et mocks doivent être nommés comme tels et ne remplacent pas une validation réelle.

## 9. Critères d'adoption par un projet

Un projet adopte cette stratégie lorsqu'il dispose :

- d'un workflow PR couvrant les contrôles rapides pertinents ;
- de tests automatisés reliés aux critères d'acceptation ;
- de permissions minimales et de déclencheurs documentés ;
- d'une séparation claire entre validations automatiques et manuelles ;
- d'une PR qui rapporte fidèlement les résultats et limites.

L'adoption se fait progressivement. Il n'est pas demandé de créer artificiellement tous les niveaux ou toutes les catégories de contrôle.
