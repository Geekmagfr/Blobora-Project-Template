# Profil — Systèmes embarqués

## Quand l'activer
Firmware, microcontrôleur, RTOS, passerelle matérielle ou logiciel exécuté sur une cible à ressources contraintes.

## Questions à traiter
- MCU/SoC, révision carte, mémoire, horloges, alimentation et contraintes thermiques ?
- Toolchain, ABI, bootloader, RTOS, contraintes temps réel et watchdog ?
- Interfaces physiques, brochage, niveaux électriques, protocoles et tolérances ?
- Mécanismes de mise à jour, récupération, sécurité et programmation en production ?

## Conception et réalisation
- Identifier précisément les références et révisions matérielles.
- Documenter pinout, alimentation, protections, timings et états sûrs.
- Définir limites mémoire/CPU, latences et comportement en cas de panne.
- Séparer HAL, logique applicative et pilotes spécifiques à la carte.
- Prévoir boot sécurisé, stockage des secrets et stratégie de mise à jour si nécessaires.

## Vérification
- Builds reproductibles et analyse statique adaptée à la toolchain.
- Tests unitaires hôte, simulateur, HIL et essais sur carte.
- Mesures réelles de consommation, timing, température et robustesse.
- Vérifier démarrage à froid, brown-out, watchdog, perte bus et récupération.

## Livrables de documentation
BOM, schéma/bloc, pinout, toolchain, flash/debug, protocole, limites temps réel, procédure de test et récupération.
