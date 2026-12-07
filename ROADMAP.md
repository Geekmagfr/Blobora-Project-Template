# Roadmap — Blobora Project Template

Un jalon n'est terminé que lorsque ses livrables sont présents, vérifiés et acceptés.

## T0 — Socle documentaire et gouvernance
- [x] Formaliser philosophie, principes et contrat commun des agents.
- [x] Définir recherche open source, archivage et évaluation des licences.
- [x] Définir délégation aux outils locaux et garde-fous.
- [x] Définir Project Hub et espaces documentaires.
- [x] Adopter GNU AGPLv3, comme Blobora Portal.
- [x] Formaliser la séparation entre licence du code et droits sur le nom/logo Blobora.
- [ ] Revue humaine et validation du socle.

## T1 — Recherche, provenance et réutilisation
- [x] Modèle de métadonnées machine-readable pour les projets similaires archivés.
- [x] Index local des projets similaires archivés et validation des fiches.
- [x] Registre machine-readable des composants tiers réellement intégrés.
- [x] Inventaire initial des manifestes, fichiers de licence et déclarations SPDX.
- [x] Procédure REUSE et exécution isolée facultative via Docker.
- [x] Politique de recherche conditionnelle des solutions propriétaires.
- [ ] Audit approfondi des licences et SBOM par écosystème (profils spécialisés, T5).

## T2 — Infrastructure locale d'assistance IA
- [ ] CLI commune et multiplateforme.
- [ ] Inventaire de dépôt et sélection de contexte.
- [ ] Contrôles documentaires, liens, métadonnées et cohérence.
- [ ] Exécution contrôlée des tests/build/lint et rapports compacts.
- [ ] Mode simulation, périmètres autorisés et journal d'exécution.

## T3 — Workflow d'ingénierie
- [ ] Modèles de besoins, exigences, spécifications et critères d'acceptation.
- [ ] ADR et revues d'architecture.
- [ ] Décomposition des tâches et gestion des dépendances.
- [ ] Stratégie de tests par catégorie de projet.
- [ ] Templates de PR et revues humaines.

## T4 — Project Hub
- [ ] Générateur de site statique depuis Markdown.
- [ ] Thème générique responsive et navigation par public.
- [ ] Lanceur local : adresse, ouverture navigateur, sortie.
- [ ] Vérification liens, images et pages manquantes.
- [ ] Séparation public/interne et contrôle avant publication.
- [ ] Exemple de publication sur hébergement statique.

## T5 — Profils spécialisés et génération de projet
- [ ] Profils optionnels : logiciel, web, Android, embarqué, électronique, CAO/3D, infrastructure.
- [ ] Adaptateurs pour différents agents et environnements.
- [ ] Assistant de création d'un projet depuis le template.
- [ ] Exemples et tests de non-régression du template.

## Principes de livraison

- Ne pas marquer une capacité comme terminée sur la seule base de sa documentation.
- Chaque jalon produit des livrables testés et une note de validation.
- Garder le noyau minimal ; profils et outils spécifiques restent optionnels.
