# Profil — Logiciel généraliste

## Quand l'activer
Application desktop, service, outil CLI, bibliothèque ou logiciel multi-composants sans spécialisation dominante.

## Questions à traiter
- Utilisateurs, systèmes supportés, modes d'installation et distribution ?
- Contrats d'API, format des données, compatibilité ascendante et stratégie de migration ?
- Modèle de menace, permissions, données personnelles et stratégie de sauvegarde ?
- Dépendances indispensables et alternatives maintenues ?

## Conception et réalisation
- Définir frontières de modules, responsabilités et contrats avant les abstractions.
- Préférer interfaces stables, configuration explicite et erreurs exploitables.
- Définir compatibilité OS/architectures, versionnement et stratégie de mise à jour.
- Séparer logique métier, interfaces et accès aux ressources lorsque cela réduit le couplage.

## Vérification
- Tests unitaires, intégration et bout-en-bout selon le risque.
- Analyse statique, formatage, build reproductible et tests de régression.
- Mesurer performance et consommation uniquement avec des scénarios représentatifs.
- Tester installation, mise à niveau, désinstallation et restauration si applicables.

## Livrables de documentation
Architecture, installation, configuration, exploitation, dépannage, API et politique de versionnement.
