# Principes d'ingénierie

Ces principes s'appliquent à tous les domaines du template. Ils guident les choix ; ils ne sont pas une obligation de complexifier chaque projet.

## 1. Paramétrique avant figé

Identifier les variables qui ont une vraie raison de varier et les exposer explicitement : dimensions, unités, options, seuils, règles, profils, chemins, environnements ou fournisseurs.

- Distinguer paramètres utilisateur, constantes physiques/métier et valeurs calculées.
- Donner des valeurs par défaut sûres et documentées.
- Valider plages, unités et combinaisons incohérentes.
- Éviter les nombres magiques et paramètres sans usage démontré.

En CAO, privilégier les modèles paramétriques et conserver les sources éditables comme référence ; STL/3MF et autres exports sont des artefacts générés. En logiciel, externaliser la configuration pertinente et séparer règles métier et détails d'environnement.

## 2. Générique, mais ancré dans un domaine réel

Concevoir à partir des concepts du domaine et des cas d'utilisation identifiés. Ne pas confondre générique et abstrait : une abstraction n'est utile que si elle représente un concept stable ou répond à plusieurs besoins réels.

Documenter les cas couverts, limites et extensions possibles.

## 3. Modulaire et à responsabilités explicites

Décomposer selon des responsabilités cohérentes. Définir interfaces, entrées/sorties, invariants et dépendances. Favoriser le remplacement indépendant d'un module lorsque cela a une valeur réelle.

Éviter dépendances circulaires, modules fourre-tout, interfaces génériques prématurées, couplages cachés et duplications de logique métier.

## 4. Réutilisable et interopérable

Avant de créer un composant, chercher s'il existe déjà dans le projet ou dans un projet libre pertinent. Si un composant peut être partagé, isoler son contrat et ses dépendances, documenter sa licence et fournir des tests autonomes.

La réutilisation ne doit pas imposer une dépendance disproportionnée aux autres projets.

## 5. Simplicité et évolutivité

Choisir la solution la plus simple qui satisfait les exigences actuelles et laisse une évolution raisonnable. Ne pas construire une plateforme universelle pour un besoin ponctuel.

Toute complexité supplémentaire doit être justifiée par un besoin, un risque réduit ou un coût futur évité.

## 6. Questions de revue

- Le besoin et les cas limites sont-ils compris ?
- Quelles dimensions doivent être paramétriques ?
- Le modèle représente-t-il le domaine plutôt qu'un seul exemple ?
- Les responsabilités et interfaces sont-elles nettes ?
- Existe-t-il un composant réutilisable ?
- L'abstraction apporte-t-elle un bénéfice concret ?
- Les dépendances et licences sont-elles acceptables ?
- Peut-on tester et faire évoluer le composant indépendamment ?
