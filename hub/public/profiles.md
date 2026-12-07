# Profils spécialisés

Le template fournit sept profils activables à la demande. Ils ajoutent des questions de conception, des exigences et des vérifications propres au domaine, sans alourdir le contrat commun lorsqu'ils ne sont pas utiles.

| Profil | Périmètre |
|---|---|
| Logiciel généraliste | Applications, bibliothèques, outils CLI et services |
| Web | Sites, applications web, API et PWA |
| Android | Applications Android, head units et périphériques |
| Systèmes embarqués | Firmware, microcontrôleurs, RTOS et passerelles |
| Électronique | Circuits, PCB, câblage et intégration électrique |
| CAO / 3D | Conception paramétrique, assemblages et fabrication additive |
| Infrastructure | Serveurs, conteneurs, réseau, stockage et CI/CD |

## Initialiser un projet

Depuis un dépôt créé avec le template :

```sh
python3 scripts/blobora.py profile list
python3 scripts/blobora.py project init
```

Ou directement en ligne de commande :

```sh
python3 scripts/blobora.py project init --name "Mon projet" --description "Description" --profiles android,embedded
```

La commande crée `.blobora-project.json` et `docs/PROJECT-PROFILE.md`. Elle ne modifie pas le code, ne choisit pas de dépendances et n'installe aucune toolchain.

Les profils peuvent être cumulés. N'activer que ceux correspondant au périmètre réel du projet.
