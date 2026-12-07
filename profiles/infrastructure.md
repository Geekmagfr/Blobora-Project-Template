# Profil — Infrastructure et auto-hébergement

## Quand l'activer
Serveurs, conteneurs, réseau, stockage, CI/CD, sauvegardes, observabilité et services auto-hébergés.

## Questions à traiter
- Environnements, OS, versions, réseau, DNS, certificats et dépendances externes ?
- Frontières de confiance, identités, secrets, exposition Internet et modèle de menace ?
- Disponibilité, RPO/RTO, sauvegarde hors site et procédures de restauration ?
- Déploiement, configuration, supervision, mises à jour et rollback ?

## Conception et réalisation
- Décrire architecture réseau, flux, ports, dépendances et zones de confiance.
- Privilégier configuration déclarative, idempotence et secrets hors dépôt.
- Épingler les versions et images ; limiter privilèges et surfaces exposées.
- Définir stockage persistant, sauvegardes chiffrées et rotation.
- Documenter reprise après incident, mises à jour et retour arrière.

## Vérification
- Validation de configuration, lint, scans d'images et dépendances.
- Tester sauvegardes par restauration réelle et périodique.
- Vérifier TLS, permissions, pare-feu, journaux et alertes.
- Tester redémarrage, panne réseau, espace disque et indisponibilité des dépendances.

## Livrables de documentation
Schémas réseau, inventaire, configuration, secrets requis (noms uniquement), sauvegardes, runbooks, supervision et plan de reprise.
