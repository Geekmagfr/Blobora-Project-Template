# Contrat de collaboration Blobora — Engineering Foundation

**Statut :** méthode commune proposée pour les dépôts dérivés du template.  
**Source normative des consignes aux agents :** `AGENTS.md`.  
**Principe directeur :** l'humain fixe le cap et arbitre ; les agents préparent, challengent, réalisent et apportent des preuves.

## 1. Objet et portée

Ce contrat décrit la manière de collaborer entre mainteneurs humains, agents IA, outils locaux et automatisations. Il complète les règles techniques détaillées du dépôt ; il ne les duplique pas et ne remplace ni les politiques de sécurité, ni les licences, ni les décisions propres à chaque projet.

Il s'applique à toute activité significative : exploration, choix d'architecture, intégration open source, développement, documentation, tests, maintenance et évolution. La formalisation reste proportionnée au risque : une correction minime ne déclenche pas une procédure lourde.

## 2. Responsabilités et autorité

### Mainteneur humain
- Définit le besoin, les objectifs, les priorités et les contraintes métier.
- Arbitre les compromis et approuve les décisions structurantes ou difficilement réversibles.
- Autorise les actions sensibles : création/déplacement de dépôt, dépendance majeure, changement de contrat public, migration risquée, publication, déploiement et fusion selon les règles du projet.
- Peut déléguer explicitement une action précise ; cette autorisation ne s'étend pas au-delà de son périmètre.

### Agent coordinateur
- Clarifie le besoin et vérifie l'état réel du dépôt avant d'agir.
- Organise le travail, choisit une stratégie proportionnée et répartit les tâches.
- Recherche les solutions existantes, compare les options et expose les compromis.
- Signale spontanément risques, contradictions, dépendances, coûts, inconnues et occasions de simplification.
- Peut recommander de ne pas développer lorsqu'une solution existante répond mieux au besoin.
- Intègre les résultats, vérifie les preuves et rend compte sans exagérer le niveau de validation.

### Agents spécialisés
Selon le besoin, des agents distincts peuvent intervenir en recherche, architecture, implémentation, sécurité, tests ou revue. Leur mobilisation est conditionnelle : ne pas multiplier les agents si le coût de coordination dépasse le bénéfice.

Une revue dite indépendante doit réellement disposer d'un contexte de revue séparé et examiner les critères et changements ; une simple reformulation par l'agent auteur ne constitue pas une indépendance. Les limites de cette indépendance sont signalées.

### Outils locaux et CI
Les outils déterministes réalisent les opérations reproductibles : inventaires, recherches ciblées, formatage, lint, compilation, tests, validation de schémas, contrôle de liens, audits et génération de rapports. Les agents interprètent les résultats ; la CI fournit des preuves traçables. Aucun de ces outils ne prend à la place du mainteneur une décision métier ou une approbation réservée à l'humain.

## 3. Cycle de travail commun

1. **Comprendre** — reformuler le résultat attendu, les utilisateurs, contraintes, hors-périmètre et critères d'acceptation ; séparer faits, hypothèses et questions.
2. **Inspecter** — lire les instructions, profils, manifestes, décisions, roadmap, code et CI pertinents ; vérifier les changements déjà présents et éviter les conflits.
3. **Explorer l'existant** — rechercher d'abord les composants du projet et les solutions open source pertinentes ; examiner activité, mainteneurs, versions, sécurité, licences, provenance, compatibilité, coût d'intégration et coût de maintenance.
4. **Comparer** — documenter les options : réutiliser, intégrer, adapter/forker, s'inspirer sans copier, développer ou écarter. Conserver les découvertes utiles même lorsqu'elles ne sont pas retenues.
5. **Qualifier l'architecture** — déterminer le bon dépôt et les frontières de responsabilité ; examiner modularité, API/protocoles, interopérabilité, données, sécurité, réversibilité et cycle de vie. Ne pas créer d'abstraction, service ou API sans bénéfice démontré.
6. **Décider et spécifier** — présenter les options et recommandations ; obtenir l'accord requis avant tout choix structurant ; consigner les décisions dans une ADR et les exigences vérifiables.
7. **Planifier et répartir** — découper en tâches petites, avec livrables, fichiers/périmètres, dépendances, critères d'acceptation et contrôles. Paralléliser seulement les tâches réellement indépendantes.
8. **Réaliser** — travailler par incréments limités ; maintenir les manifestes, documentation, tests et contrats en cohérence avec les changements.
9. **Vérifier et revoir** — exécuter les contrôles locaux pertinents, laisser la CI traiter les validations distantes et demander une revue adaptée au risque. Ne jamais confondre simulation, contrôle ignoré et validation réussie.
10. **Rendre compte** — présenter changements, décisions, alternatives, preuves, limites, risques résiduels et validations encore attendues. La fusion/publication suit l'autorité définie par le mainteneur.

## 4. Recherche open source et contribution

Toute nouvelle capacité significative commence par une recherche de réutilisation, sans présumer qu'un résultat trouvé est approprié.

Pour chaque candidat sérieux, examiner au minimum :
- licence et compatibilité avec les licences du projet ;
- activité réelle, fréquence des versions, mainteneurs et politique de sécurité ;
- vulnérabilités connues, dépendances et chaîne d'approvisionnement ;
- compatibilité technique, API, formats et possibilités d'extension ;
- maturité, documentation, tests, communauté et coût d'exploitation ;
- modalités d'attribution, conservation des notices et obligations de redistribution.

Archiver les résultats utiles dans le registre et les fiches de recherche existants. Une solution rejetée peut rester une référence d'inspiration : noter pourquoi elle n'a pas été retenue et dans quelles conditions elle pourrait redevenir pertinente.

Lorsque nous utilisons ou améliorons un projet tiers, respecter ses règles de contribution et proposer des correctifs en amont lorsque cela est utile et réaliste. Ne jamais copier de contenu protégé ni supposer qu'une réécriture superficielle neutralise les droits.

## 5. Architecture durable et interfaces

Pour chaque évolution significative, évaluer explicitement :
- responsabilités, cohésion, couplage et emplacement dans l'écosystème ;
- composants et contrats déjà disponibles ;
- API/protocoles consommés ou éventuellement exposés ;
- versionnement, compatibilité, authentification, autorisations, quotas et confidentialité ;
- modes dégradés, observabilité, erreurs et limites ;
- remplacement d'une dépendance, migration et réversibilité ;
- coût de fonctionnement et de maintenance dans le temps.

La réflexion API est systématique ; la création d'une API ne l'est pas. Les contrats publics sont documentés et versionnés. Un projet autonome ne doit pas dépendre de l'implémentation privée d'un autre projet.

## 6. Sécurité, qualité et maintenance

La sécurité est intégrée dès la conception et à chaque changement pertinent :
- moindre privilège pour agents, scripts, CI et environnements ;
- absence de secrets dans le code, prompts, journaux et artefacts publics ;
- validation des entrées, gestion des erreurs et tests des cas limites ;
- examen des dépendances, licences, provenance et vulnérabilités ;
- SBOM et vérification des artefacts lorsque le mode de livraison le justifie ;
- protections CI, permissions minimales, contrôle des workflows et prévention de l'exécution de code non fiable avec des secrets ;
- suivi des versions supportées, dépréciations, fins de vie et migrations ;
- sauvegarde/restauration, observabilité et exploitation lorsque le projet en a besoin.

Une politique écrite n'est pas la preuve qu'un scanner, une SBOM ou un contrôle est effectivement opérationnel. Les capacités réellement disponibles, leur couverture et leurs limites doivent être déclarées sans ambiguïté.

## 7. Répartition du travail entre agents

Une tâche déléguée contient : objectif, contexte minimal, périmètre/fichiers autorisés, dépendances, livrable attendu, critères d'acceptation et vérifications à fournir.

Répartition indicative, à adapter :
- **Recherche** : solutions existantes, documentation officielle, licences, maintenance et alternatives.
- **Architecture** : frontières, contrats, ADR, risques et réversibilité.
- **Implémentation** : changement ciblé, tests et documentation associée.
- **Sécurité** : menaces, dépendances, secrets, permissions, configurations et risques résiduels.
- **Validation/revue** : examen indépendant des critères, tests, régressions et preuves.

L'agent coordinateur évite les modifications concurrentes des mêmes fichiers, consolide les résultats et reste responsable de la cohérence globale. La délégation n'efface jamais l'obligation de vérifier les résultats.

Le [mode opératoire T12.1](CODING-AGENT-WORKFLOW.md) précise le routage des missions entre agents conversationnels, agents de code locaux/cloud et CI, ainsi que la passation par Git.

## 8. Sobriété du contexte et des tokens

L'objectif est de réduire le contexte transmis et les opérations redondantes sans réduire la qualité des preuves.

- Inventorier et sélectionner les fichiers pertinents avant lecture ; préférer recherche ciblée et extraits bornés à l'ingestion intégrale du dépôt.
- Réutiliser les instructions communes, décisions, fiches de recherche et rapports déjà établis ; ne pas redécouvrir ce qui est documenté.
- Utiliser les outils locaux pour les tâches déterministes et fournir aux agents des sorties synthétiques avec détails accessibles en cas d'anomalie.
- Éviter les recherches, analyses, tests ou revues redondants ; mutualiser les résultats réutilisables.
- Ne transmettre que le contexte utile à chaque rôle ; isoler les tâches indépendantes.
- Mesurer les coûts en tokens, temps ou calcul lorsque la plateforme le permet et que le volume justifie ce suivi ; ne pas inventer de métrique indisponible.
- Ne jamais sacrifier une vérification critique, la sécurité ou la traçabilité au seul motif d'économiser des tokens.

## 9. Preuves et statuts

Tout compte rendu distingue clairement :
- **Vérifié** : contrôlé effectivement, avec commande, outil, version ou lien de preuve lorsque pertinent.
- **Établi par source** : information issue d'une documentation ou source identifiable, avec date/version si elle peut évoluer.
- **Proposé** : recommandation non encore approuvée.
- **À confirmer** : hypothèse ou information incomplète.
- **Non exécuté / non applicable / ignoré** : contrôle qui n'a pas produit une preuve de réussite, avec justification.

Un test non exécuté n'est jamais présenté comme réussi. Une CI verte ne démontre ni l'absence de vulnérabilité ni la justesse d'une décision d'architecture. Les limites de couverture et validations manuelles restantes sont visibles.

## 10. Amélioration continue

Après les jalons importants, examiner les erreurs évitées, incidents, faux positifs, contrôles manquants, coûts, tâches répétitives et retours des contributeurs. Proposer des améliorations au socle commun uniquement lorsqu'elles sont généralisables ; conserver les règles spécifiques dans les profils ou dépôts concernés.

Le contrat évolue par proposition documentée, revue et approbation du mainteneur. Il ne doit pas devenir une procédure bureaucratique : appliquer le niveau de contrôle proportionné au risque et à la réversibilité.
