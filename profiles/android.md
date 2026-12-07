# Profil — Android

## Quand l'activer
Application Android, Android Automotive, application embarquée sur autoradio ou intégration avec périphériques Android.

## Questions à traiter
- Versions Android/API réellement disponibles, constructeur, ABI et restrictions OEM ?
- Téléphones, tablettes, head units, écrans et densités ciblés ?
- Permissions, services en arrière-plan, cycle de vie, stockage et politiques batterie ?
- Dépendances matérielles, interfaces USB/Bluetooth/Wi-Fi, CAN/OBD ou autres protocoles ?
- Distribution hors Play Store, signature, mise à jour et retour arrière ?

## Conception et réalisation
- Distinguer version annoncée par le constructeur et capacités réellement testées.
- Définir minSdk/targetSdk, ABI, permissions minimales et matrice appareils.
- Isoler les accès matériels derrière des interfaces testables et simulateurs.
- Prévoir fonctionnement dégradé, reconnexion, timeouts et journalisation sans données sensibles.
- Définir stratégie de signature et conservation sécurisée des clés hors Git.

## Vérification
- Tests unitaires JVM, instrumentation et tests sur appareils réels.
- Émulateurs pour les scénarios génériques ; matériel réel pour les comportements OEM/périphériques.
- Vérifier installation, mise à jour, permissions révoquées, redémarrage et perte de connexion.
- Générer SBOM à partir des dépendances Gradle et vérifier licences transitives.

## Livrables de documentation
Matrice appareils/API/ABI, permissions, installation APK, signature, mise à jour, interfaces matérielles, tests réels et simulateurs.
