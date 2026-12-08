# API-01 — Spécification transversale API et interopérabilité

**Statut :** proposition de spécification — revue et validation du mainteneur requises  
**Portée :** tous les projets utilisant Blobora Project Template  
**Principe directeur :** systématiser la réflexion sur les API et les contrats d'intégration, sans rendre leur création systématique.

## 1. Contexte et intention

Les projets Blobora doivent pouvoir tirer parti des capacités proposées par d'autres logiciels et services, puis rendre leurs propres fonctions réutilisables lorsque cela présente un intérêt. Une application ne doit pas être conçue comme un silo, mais elle ne doit pas non plus devenir dépendante d'une plateforme centrale ou d'un réseau de services artificiel.

Cette spécification établit une méthode commune pour identifier, choisir, concevoir, sécuriser, documenter, tester et maintenir les interfaces d'intégration.

Elle couvre trois besoins distincts :
1. **Consommer** : utiliser les API et protocoles de services tiers.
2. **Exposer** : fournir une API ou une interface stable à des consommateurs externes.
3. **Découpler** : définir des contrats entre composants internes, sans imposer un transport réseau.

La règle est **API-aware by default, API-first when justified** : l'analyse est systématique ; la mise en œuvre dépend du besoin démontré.

## 2. Objectifs

- Favoriser la réutilisation des services et composants existants avant de redévelopper leurs fonctions.
- Permettre à plusieurs interfaces, applications ou projets de consommer une même capacité.
- Préserver l'autonomie fonctionnelle et le cycle de vie propre de chaque projet.
- Réduire le couplage aux fournisseurs externes par des adaptateurs explicites.
- Définir des contrats compréhensibles, documentés, testables et versionnés.
- Intégrer sécurité, confidentialité, disponibilité, coûts et maintenance dès la conception.
- Permettre aux agents IA d'identifier les opportunités, de documenter les choix et de maintenir les inventaires.
- Préparer une interopérabilité humaine, logicielle et, lorsque pertinent, avec des agents IA.

## 3. Hors objectifs

Cette spécification n'impose pas :
- une API réseau à chaque application ou module ;
- REST comme protocole universel ;
- une architecture microservices ;
- une passerelle API, un service mesh, un bus d'événements ou un registre central ;
- une dépendance obligatoire à Blobora Portal ;
- l'ouverture publique de toutes les interfaces ;
- l'exposition de données simplement parce qu'elles sont techniquement accessibles ;
- la création d'un SDK pour chaque API ;
- l'adoption d'un fournisseur, d'un framework ou d'un langage particulier.

Une fonction locale, une bibliothèque, une interface de langage ou un appel direct peut être préférable à une API HTTP. La simplicité et l'autonomie priment sur la multiplication des couches.

## 4. Qualification obligatoire avant conception

Pour toute nouvelle fonctionnalité significative, évolution d'architecture ou intégration, l'agent examine les questions suivantes et consigne une réponse proportionnée.

### 4.1 API et services externes à consommer

- Un service existant propose-t-il une API ou un protocole officiel répondant au besoin ?
- Le service est-il libre, propriétaire ou soumis à des conditions particulières ?
- Quelles fonctions, données et limites sont réellement accessibles ?
- Quelles sont la licence du client/SDK, les conditions d'utilisation des données, les quotas, les coûts et les contraintes de redistribution ?
- Le service peut-il être remplacé ou désactivé ?
- Existe-t-il une solution locale, auto-hébergeable ou ouverte préférable ?

### 4.2 Capacités à exposer

- Une autre application ou interface pourrait-elle réutiliser cette fonction ?
- Le besoin existe-t-il au-delà de l'interface actuelle ?
- Les données et opérations ont-elles un propriétaire clairement identifié ?
- Une API stable apporte-t-elle un bénéfice réel aux consommateurs ?
- Faut-il exposer une interface privée, partenaire, locale ou publique ?
- Quelles données et opérations doivent rester internes ?

### 4.3 Contrats internes

- Les composants sont-ils trop dépendants de leurs détails d'implémentation ?
- Un contrat local explicite suffit-il ?
- Un événement ou une file de messages est-il réellement nécessaire ?
- Une abstraction supplémentaire réduit-elle le couplage ou ne fait-elle que déplacer la complexité ?

### 4.4 Conclusion obligatoire

La note de conception indique l'une des conclusions suivantes pour chaque axe pertinent :
- **À consommer** : service/API retenu, avec justification.
- **À exposer** : capacité et consommateurs visés.
- **Contrat interne** : interface nécessaire et mode d'appel.
- **Non pertinent** : absence d'API justifiée par le périmètre, l'absence de consommateur, le coût ou la complexité.
- **À réexaminer** : opportunité identifiée mais reportée, avec déclencheur de réévaluation.

Ne pas créer une API uniquement pour remplir cette grille.

## 5. Choix du mécanisme d'interopérabilité

Choisir le mécanisme en fonction du besoin, de l'environnement, des contraintes de sécurité et des consommateurs.

| Mécanisme | Cas d'usage privilégié | Points de vigilance |
|---|---|---|
| Fonction/interface locale | Découplage dans un même processus ou paquet | Contrat et dépendances, sans réseau inutile |
| HTTP / REST | Ressources et opérations accessibles par plusieurs clients | Authentification, versionnement, pagination, erreurs |
| OpenAPI | Description des contrats HTTP compatibles | Ne remplace ni les tests ni la sécurité |
| Webhooks | Notification d'un événement vers un système abonné | Signature, répétition, ordre, rejeu et idempotence |
| SSE | Flux serveur vers client, principalement unidirectionnel | Reconnexion, authentification, charge |
| WebSocket | Échanges bidirectionnels en temps réel | Sessions, autorisations, limites et reconnexion |
| MQTT | Télémétrie, IoT et messagerie légère | ACL par topic, TLS, QoS, rétention et disponibilité du broker |
| GraphQL | Consultation de données liées avec besoins clients variables | Complexité, contrôle des coûts et autorisations au niveau des champs |
| RPC / gRPC ou équivalent | Contrats typés entre services lorsque l'environnement le justifie | Compatibilité, outillage et complexité opérationnelle |
| Formats et protocoles spécialisés | Écosystèmes disposant de standards propres | Conformité aux spécifications et compatibilité des versions |
| MCP | Exposer des outils et ressources à des agents IA | Frontière de confiance, permissions et distinction avec l'API métier |

Cette liste est indicative et évolutive. L'agent compare au minimum une solution simple et une solution plus structurée lorsque le choix a un impact architectural.

## 6. Architecture des intégrations externes

Lorsqu'un projet consomme un fournisseur tiers, isoler autant que raisonnablement possible son API derrière un adaptateur :

`Fonction métier → Port / contrat interne → Adaptateur fournisseur → API tierce`

L'adaptateur traduit les modèles, erreurs, capacités et limitations du fournisseur vers le contrat interne.

Exigences :
- ne pas disperser les appels spécifiques au fournisseur dans les composants métier ;
- ne pas faire fuiter les objets propriétaires du fournisseur dans tout le domaine métier ;
- déclarer les capacités réellement supportées par chaque adaptateur ;
- distinguer fonction indisponible, donnée absente, erreur temporaire et refus d'autorisation ;
- permettre le remplacement ou la désactivation d'un fournisseur lorsque le besoin le justifie ;
- conserver la provenance et la date de récupération lorsque cela importe ;
- documenter les dépendances à un compte, une clé, un abonnement, une région ou un environnement particulier.

L'abstraction reste proportionnée : un adaptateur minimal suffit pour une intégration simple. Ne pas construire un framework de connecteurs sans plusieurs cas d'usage concrets.

## 7. Conception des API exposées

Toute API exposée précise :
- son objectif, ses consommateurs et son propriétaire ;
- son périmètre : interne, locale, privée, partenaire ou publique ;
- ses ressources, opérations, événements et formats ;
- ses règles d'authentification et d'autorisation ;
- les données accessibles et les opérations sensibles ;
- ses limites, quotas et conditions d'utilisation ;
- sa politique de compatibilité, de versionnement et de dépréciation ;
- ses erreurs, délais, reprises et comportements dégradés.

Pour une API HTTP, étudier OpenAPI comme format de description machine-readable. Pour les événements asynchrones, étudier un contrat adapté, par exemple AsyncAPI, lorsque cela apporte une valeur réelle.

Les conventions couvrent, selon le protocole : noms stables, validation des entrées, pagination/filtrage/tri, erreurs documentées, idempotence, limites de taille et de fréquence, délais et reprises, compatibilité des champs facultatifs, unités, fuseaux horaires et encodages.

Les contrats sont indépendants de l'interface graphique. Une UI ne doit pas devenir l'unique définition implicite d'une API.

## 8. Sécurité, identité et confidentialité

La sécurité est une exigence de conception, pas une étape ajoutée après l'intégration.

- Appliquer le moindre privilège et refuser par défaut les opérations non autorisées.
- Authentifier les clients et autoriser chaque opération sensible côté serveur ou dans une couche de confiance.
- Séparer authentification, autorisation et visibilité dans l'interface.
- Limiter permissions, scopes, ressources et durées des jetons.
- Utiliser TLS pour les communications réseau sensibles.
- Valider les entrées et traiter les réponses externes comme des données non fiables.
- Prévoir protection contre rejeu, falsification, usurpation, injection et épuisement de ressources selon le protocole.
- Ne jamais supposer qu'un réseau local est sûr.
- Ne jamais versionner clés API, jetons, mots de passe, certificats privés ou secrets de webhook.
- Ne pas exposer un secret serveur dans du JavaScript, une application cliente ou un artefact public.
- Utiliser un mécanisme de configuration/secrets adapté et documenter les variables requises sans leurs valeurs.
- Prévoir rotation, révocation et renouvellement des identifiants.
- Masquer les secrets dans logs, rapports, traces et erreurs.
- Classifier les données échangées et minimiser celles transmises.
- Documenter finalité, destinataire, conservation, suppression et éventuels transferts.
- Ne jamais transmettre silencieusement des données sensibles ou personnelles à un fournisseur.

## 9. Fiabilité, coûts et modes dégradés

Pour chaque intégration externe, analyser délais d'attente, limites de taille, quotas, coûts, indisponibilité, maintenance, changements de version, erreurs, reprises, idempotence, dédoublonnage, cache, fonctionnement hors ligne et synchronisation différée lorsque pertinents.

Le cache ne doit pas contourner les licences, conditions d'utilisation ou obligations de fraîcheur. Une donnée périmée doit pouvoir être identifiée comme telle.

## 10. Versionnement et cycle de vie

Chaque contrat durable dispose d'une stratégie de compatibilité.

- Identifier explicitement la version du contrat lorsque plusieurs versions peuvent coexister.
- Préférer les évolutions compatibles : ajout de champs facultatifs, nouvelles opérations isolées et valeurs extensibles.
- Considérer comme potentiellement incompatibles les suppressions, renommages, changements de sens, d'unités, de validation ou de comportement.
- Documenter changements, migrations, coexistence et échéances de retrait.
- Ne pas retirer une version tant que les consommateurs connus ne sont pas migrés ou qu'une décision de fin de support n'est pas prise.
- Maintenir une matrice des consommateurs et versions supportées lorsque le nombre d'intégrations le justifie.
- Suivre les API tierces, SDK et versions de protocoles dépréciés ou en fin de vie.

Le versionnement peut être sémantique, par version de schéma, par chemin HTTP ou selon la convention du protocole retenu. La convention choisie doit être explicite ; aucune stratégie unique n'est imposée à tous les transports.

## 11. Documentation et inventaire

Chaque projet maintient une trace proportionnée de ses intégrations API.

Pour chaque API consommée ou exposée, enregistrer lorsque pertinent :
- identifiant et nom du service/contrat ;
- rôle : consommée, exposée ou interne ;
- fournisseur et URL documentaire officielle ;
- propriétaire et responsable ;
- protocole, format et version du contrat ;
- fonctionnalités utilisées ou fournies ;
- portée d'accès et mécanisme d'authentification (sans secret) ;
- dépendances et exigences d'environnement ;
- quotas, coûts, limites et conditions importantes ;
- données échangées et niveau de sensibilité ;
- comportement hors ligne/dégradé ;
- stratégie de test ;
- état : proposé, actif, suspendu, déprécié ou retiré ;
- date de dernière vérification lorsque nécessaire.

Ne jamais recopier secrets ou données personnelles. Ne pas dupliquer inutilement les informations déjà gérées par un manifeste, un lockfile ou une SBOM : établir des références croisées.

Un catalogue central ou tableau de bord multi-projets pourra être ajouté si le volume le justifie. Il ne constitue pas un prérequis à l'autonomie des projets.

## 12. Tests et preuves de compatibilité

Adapter les tests à la criticité et au contrat :
- tests unitaires des adaptateurs et conversions ;
- tests de contrat sur requêtes, réponses, schémas et erreurs ;
- tests d'intégration avec environnement de test ou fournisseur simulé ;
- tests de compatibilité avec les versions supportées ;
- tests de sécurité des autorisations, entrées et secrets ;
- tests de reprise, idempotence, quotas et indisponibilité lorsque pertinents ;
- tests de bout en bout pour les parcours essentiels.

Les tests ne doivent pas dépendre systématiquement d'un service public réel ni consommer des quotas de production. Les mocks reflètent les contrats documentés ; ils ne prouvent pas à eux seuls la compatibilité avec le fournisseur réel.

Documenter les contrôles non exécutés et les validations manuelles restantes. Un service tiers non disponible en CI ne doit pas être déclaré compatible sans autre preuve.

## 13. Gouvernance et responsabilités

- Le projet consommateur est responsable de ses identifiants, autorisations, données et obligations envers le fournisseur.
- Le projet fournisseur est responsable de la documentation et de la compatibilité de ses contrats exposés selon son niveau d'engagement.
- Un adaptateur est maintenu par le projet qui en dépend, sauf responsabilité explicitement partagée.
- Un contrat partagé nécessite un propriétaire, une procédure de changement et une politique de compatibilité.
- Les décisions structurantes, les changements de frontière de confiance et les expositions de données sensibles nécessitent une revue humaine.
- Une API publique n'est pas automatiquement stable, supportée ou ouverte à tous : son statut doit être documenté.

## 14. Exigences pour les agents IA

Avant une conception ou une intégration significative, l'agent doit :
1. Lire les décisions, spécifications, profils et manifestes pertinents.
2. Rechercher les API officielles et composants existants ; privilégier les sources primaires.
3. Vérifier licence, maintenance, documentation, versions, limites, conditions et sécurité.
4. Qualifier les besoins d'API consommées, exposées et de contrats internes.
5. Comparer les mécanismes adaptés sans présumer que REST ou un service réseau est requis.
6. Définir responsabilités, données, permissions, secrets et frontières de confiance.
7. Prévoir adaptateur, stratégie de remplacement et modes dégradés pour les dépendances externes significatives.
8. Définir versionnement, documentation, inventaire et tests de contrat.
9. Mettre à jour documentation et déclarations de dépendances dans la même PR que le changement.
10. Expliquer pourquoi une API n'est pas pertinente lorsqu'aucune interface n'est retenue.

L'agent ne doit jamais inventer un endpoint, un scope, un quota, une capacité fournisseur ou une garantie de compatibilité. Toute information non vérifiée doit être signalée comme hypothèse.

L'agent peut proposer une API ou un connecteur, mais ne doit pas publier une interface réseau, créer des identifiants, ouvrir un accès public ou engager un fournisseur payant sans autorisation explicite du mainteneur.

## 15. Livrables attendus dans un projet

Selon l'ampleur du besoin, le projet fournit :
- une note de qualification API dans la spécification ou l'architecture ;
- un inventaire des API consommées/exposées, ou une justification de son absence ;
- des contrats versionnés et leur documentation ;
- une description des configurations et secrets requis ;
- une analyse des données et permissions ;
- les tests de contrat et d'intégration pertinents ;
- une stratégie de maintenance et de dépréciation.

Ne pas créer un fichier distinct pour chaque livrable si un document existant peut les accueillir clairement. Les documents doivent rester maintenables et ne pas devenir des copies concurrentes.

## 16. Critères d'acceptation de cette spécification

- [ ] Les règles distinguent réflexion obligatoire et création facultative d'API.
- [ ] Les API consommées, exposées et les contrats internes sont traités.
- [ ] Les projets autonomes ne sont pas forcés à dépendre de Portal ou d'un service central.
- [ ] Le choix de protocole est motivé par le cas d'usage.
- [ ] Les adaptateurs isolent les fournisseurs externes sans abstraction excessive.
- [ ] Sécurité, confidentialité, secrets, quotas, disponibilité et coûts sont couverts.
- [ ] Versionnement, dépréciation, documentation, inventaire et tests sont définis.
- [ ] Les règles destinées aux agents IA sont actionnables et vérifiables.
- [ ] Les exemples et références ne prétendent pas démontrer une implémentation existante.
- [ ] La spécification a fait l'objet d'une revue humaine et a été acceptée par le mainteneur.

## 17. Découpage proposé après validation

1. **API-01 — Spécification transversale** : valider le présent document, ses exigences et ses limites.
2. **API-02 — Règles des agents et modèles** : intégrer la qualification dans AGENTS.md et les modèles de spécification/architecture.
3. **API-03 — Inventaire projet** : choisir un format proportionné pour déclarer API consommées, exposées et contrats internes, sans doublonner les manifestes existants.
4. **API-04 — Contrats et validation** : définir recommandations OpenAPI/AsyncAPI, tests de contrat et contrôles automatisables selon les profils.
5. **API-05 — Pilotes multi-projets** : expérimenter sur plusieurs projets Blobora de natures différentes, notamment une application web et un projet autonome/embarqué.
6. **API-06 — Évaluation d'un catalogue transversal** : décider, sur la base des pilotes, si un inventaire central ou une intégration Portal apporte une valeur suffisante.

Les tâches ultérieures ne sont pas réputées approuvées par la seule présence de ce découpage. Elles seront affinées après revue de cette spécification et des pilotes.

## 18. Questions à trancher en revue

- Où placer l'inventaire de projet : document Markdown, manifeste déclaratif dédié ou extension d'un mécanisme existant ?
- Quels contrôles peuvent être automatisés sans accès réseau ni secrets ?
- Quels profils spécialisés nécessitent des recommandations supplémentaires (web, mobile, IoT, embarqué, infrastructure) ?
- Quel niveau de compatibilité/versionnement exiger selon la portée et la criticité d'une API ?
- À partir de quel nombre de projets un catalogue central devient-il réellement utile ?
- Quelles conventions communes sont indispensables et lesquelles doivent rester propres à chaque écosystème ?

Ces questions évitent de figer trop tôt les outils et formats.
