# Roadmap — Blobora Project Template

Un jalon n'est terminé que lorsque ses livrables sont présents, vérifiés et acceptés.

## T0 — Socle documentaire et gouvernance
- [x] Formaliser philosophie, principes et contrat commun des agents.
- [x] Définir recherche open source, archivage et évaluation des licences.
- [x] Définir délégation aux outils locaux et garde-fous.
- [x] Définir Project Hub et espaces documentaires.
- [x] Adopter GNU AGPLv3, comme Blobora Portal.
- [x] Formaliser la séparation entre licence du code et droits sur le nom/logo Blobora.

## T1 — Recherche, provenance et réutilisation
- [x] Métadonnées machine-readable pour les projets similaires archivés.
- [x] Index local et validation des fiches de recherche.
- [x] Registre distinct des composants tiers intégrés.
- [x] Inventaire initial des manifestes, licences et déclarations SPDX.
- [x] Procédure REUSE et utilisation Docker facultative.
- [x] Recherche des alternatives propriétaires uniquement sur demande.
- [ ] Audit approfondi des licences et SBOM par écosystème (T5).

## T2 — Infrastructure locale d'assistance IA
- [x] CLI commune Python 3.11+, sans dépendance externe.
- [x] Inventaire ciblé du dépôt.
- [x] Sélection de contexte explicite ou basée sur les changements Git.
- [x] Exclusion des dossiers générés et fichiers sensibles connus ; redaction heuristique.
- [x] Contrôles JSON et liens Markdown locaux.
- [x] Exécution des contrôles configurés, en simulation par défaut et avec autorisation explicite.
- [ ] Validation multi-plateforme macOS, Linux et Windows par les mainteneurs.

## T3 — Workflow d'ingénierie
- [x] Cycle de traçabilité besoin → exigences → spécification → architecture → tâches → tests → revue.
- [x] Modèles de besoins, exigences, spécifications et critères d'acceptation.
- [x] Modèle ADR et historique des décisions.
- [x] Décomposition des tâches, dépendances, risques et critères de fin.
- [x] Stratégie de tests adaptable aux projets logiciels et non logiciels.
- [x] Modèle de revue et workflow PR reliant les preuves.
- [ ] Validation du workflow sur un projet Blobora réel.

## T4 — Project Hub
- [x] Générateur statique Markdown via MkDocs, sans base de données.
- [x] Thème responsive intégré et navigation par public.
- [x] Lanceur local : adresse, ouverture navigateur, sortie et arrêt propre.
- [x] Vérification des liens/images et des frontières public/interne.
- [x] Build public isolé de la documentation interne.
- [x] Procédure de publication sur hébergement statique, sans déploiement automatique.
- [ ] Revue humaine du site généré et validation sur macOS/Windows.

## T5 — Profils spécialisés et génération de projet
- [x] Profils optionnels : logiciel, web, Android, embarqué, électronique, CAO/3D, infrastructure.
- [x] Adaptateurs documentés pour Claude Code, ChatGPT, Copilot et agents AGENTS.md ; contrat commun non dupliqué.
- [x] Assistant interactif/CLI de création de projet, configuration des profils et génération des consignes actives sans écraser les sources.
- [x] Guide d'audit licences/dépendances/SBOM par écosystème avec outils facultatifs et limites documentées.
- [x] Catalogue versionné, tests de validation des profils et de non-écrasement ; validation multi-projets réels reste à effectuer.
- [x] PR T5 fusionnée dans main ; validation sur plusieurs projets réels à poursuivre.

## T6 — Manifeste des besoins d'environnement\n- [x] Définir un manifeste JSON versionné et son schéma.\n- [x] Rendre sa maintenance obligatoire dans le contrat commun des agents.\n- [x] Ajouter un exemple couvrant outils, fichiers de projet et matériel.\n- [x] Documenter la détection déclarative sans exécution de commandes issues du dépôt.\n- [ ] Valider le format et les usages sur plusieurs dépôts Blobora réels.\n- [ ] Étendre les outils locaux pour inventorier et diagnostiquer les besoins déclarés.\n\n## T7 — Stratégie de validation continue (CI-01)
- [x] Définir les niveaux de validation PR rapide, PR complète, compatibilité, livraison et maintenance.
- [x] Définir une CI documentaire proportionnée, distincte des validations applicatives, avec revue humaine des documents normatifs.
- [x] Formaliser le catalogue de contrôles, les exigences de sécurité et les règles de conception des workflows.
- [x] Rendre obligatoire l'analyse de couverture CI et la mise à jour des workflows par les agents IA.
- [x] Définir la distinction entre résultats automatisés, ignorés, non applicables et validations manuelles.
- [ ] Expérimenter l'adoption sur plusieurs dépôts Blobora avant de définir un éventuel manifeste machine-readable.

## T8 — Gouvernance architecturale et frontières entre projets
- [x] Définir les critères de choix entre cœur de plateforme, module natif, projet indépendant, adaptateur externe et intégration d'un tiers.
- [x] Rendre la qualification architecturale préalable obligatoire dans le contrat commun des agents.
- [x] Intégrer cette étape au workflow d'ingénierie et documenter les cas où l'accord du mainteneur est requis.
- [ ] Valider l'adoption de la directive dans plusieurs dépôts Blobora existants.
- [ ] Vérifier que les agents distinguent correctement autonomie fonctionnelle, intégration Portal et statut officiel sur des cas réels.


## T9 — Sécurité et cycle de vie des composants tiers
- [ ] Définir un inventaire exhaustif des dépendances directes, transitives, optionnelles, embarquées et des runtimes.
- [ ] Définir une SBOM par livraison (CycloneDX ou SPDX), avec provenance, versions, licences et limites de couverture.
- [ ] Normaliser les contrôles de vulnérabilités, leur fréquence, la sévérité, les seuils et le traitement des faux positifs / risques acceptés.
- [ ] Définir le suivi du cycle de vie : versions supportées, fin de vie, mises à jour disponibles, compatibilité et migrations majeures.
- [ ] Exiger une stratégie de compatibilité des runtimes et plateformes, incluant les nouvelles versions et les versions en fin de vie.
- [ ] Détecter les API et fonctions dépréciées, leur remplacement recommandé et leur suppression avant retrait du runtime.
- [ ] Formaliser le rôle du mainteneur : arbitrage des mises à niveau, revue des changements incompatibles, tests et validation des migrations.
- [ ] Définir les contrats de déclaration des composants et les rapports machine-readable consommables par les outils d'administration.
- [ ] Séparer les crédits publics des détails opérationnels internes (versions, vulnérabilités, chemins et rapports).
- [ ] Expérimenter le dispositif sur Blobora Portal et au moins un autre dépôt avant généralisation.

### T9.1 — Premier socle automatisé du template

- [x] Configurer Dependabot pour les dépendances Python et les actions GitHub.
- [x] Ajouter un scan OSV des manifestes et lockfiles reconnus, sur chaque PR, push, planification et déclenchement manuel.
- [x] Vérifier en CI la couverture effective sur le manifeste Python présent et le comportement en cas d'alerte.
- [x] Documenter les limites du scan et les réglages GitHub qui exigent une intervention administrative.
- [x] Déployer et vérifier le scan automatisé des secrets sur l'historique Git complet.
- [ ] Définir la génération de SBOM par artefact lors de la première livraison distribuée.
- [x] Mettre en place et valider les builds stricts MkDocs/Zensical et la parité initiale des routes HTML.
- [ ] Effectuer une revue visuelle et fonctionnelle humaine, puis décider avant la fin de vie annoncée du 5 mai 2027.

## T10 — API et interopérabilité

- [ ] Valider la spécification transversale : réflexion API systématique, création conditionnelle et autonomie des projets.
- [ ] Intégrer les règles de qualification des API consommées, exposées et contrats internes dans le contrat commun des agents et les modèles d'ingénierie.
- [ ] Définir un inventaire de projet proportionné, sans doublonner les manifestes d'environnement, lockfiles ou SBOM.
- [ ] Définir les conventions de contrats, documentation, versionnement, dépréciation et tests adaptées aux protocoles retenus.
- [ ] Définir les exigences de sécurité, confidentialité, secrets, quotas, coûts, disponibilité et modes dégradés.
- [ ] Expérimenter sur plusieurs projets Blobora de natures différentes et vérifier l'autonomie hors Portal.
- [ ] Décider sur preuves si un catalogue transversal ou une intégration Portal apporte une valeur réelle.

## T11 — Mémoire des idées, veille et enseignements

- [x] Définir les trois catégories complémentaires : idées/besoins, veille/ressources open source, décisions/enseignements.
- [x] Formaliser la provenance, l'attribution et la distinction entre proposition, fait et décision approuvée.
- [x] Définir les liens entre registre d'idées, fiches de recherche, ADR, spécifications, jalons et PR sans duplication.
- [x] Fournir un modèle de registre réutilisable et intégrer les règles au contrat commun des agents.
- [ ] Valider le dispositif sur Blobora Portal et un autre dépôt existant.
- [ ] Définir les besoins éventuels d'indexation ou d'automatisation après retour d'expérience.

## T12 — Contrat de collaboration et conduite proactive des agents

- [x] Formaliser les responsabilités du mainteneur, de l'agent coordinateur, des agents spécialisés, des outils locaux et de la CI.
- [x] Décrire un cycle commun : comprendre, inspecter, rechercher, comparer, qualifier l'architecture, décider, planifier, réaliser, vérifier et rendre compte.
- [x] Rendre explicites le devoir de conseil proactif, le droit de recommander de ne pas développer et la distinction entre proposition et décision approuvée.
- [x] Encadrer la délégation conditionnelle, les tâches isolées et la revue réellement indépendante.
- [x] Formaliser la sobriété du contexte et des tokens sans sacrifier les vérifications.
- [x] Ajouter les contrôles de recherche, d'architecture, de sécurité et de preuves au modèle de PR.
- [ ] Faire relire et accepter le contrat par le mainteneur.
- [ ] Valider son adoption sur plusieurs dépôts Blobora et ajuster à partir des retours.


### T12.1 — Transition prioritaire vers les agents de code (décision du 9 décembre 2026)

Voir [mode opératoire](docs/CODING-AGENT-WORKFLOW.md). Priorité transversale avant les nouveaux chantiers non urgents ; ne pas interrompre une correction de sécurité ou un travail en cours sans évaluation.

- [ ] Revoir et accepter le mode opératoire et les garde-fous.
- [ ] Pilote Local Manager : prise en main du clone local, permissions et tests simulés.
- [ ] Diagnostic matériel Apple Container en lecture seule, sans intervention de l'humain comme relais de commandes.
- [ ] Première mission complète jusqu'à une PR vérifiée et bilan des interventions humaines.
- [ ] Retour d'expérience et décision de généralisation progressive à Portal et aux autres dépôts concernés.

## T7 — Extension CI-04 : consolidation transversale et efficacité

Voir [audit CI-04](docs/CI-TRANSVERSAL-AUDIT.md) et [veille CI](docs/research/reports/2026-12-09-ci-transversal.md). Plan proposé, résultats à vérifier avant de cocher les étapes.

- [x] CI-04.1 — Revoir et accepter l'audit et la baseline (PR 30 fusionnée, cinq workflows réussis).
- [x] CI-04.2 — Classificateur portable et tests de couverture, sans affaiblissement (PR 31 fusionnée, quatre workflows réussis).
- [x] CI-04.3 — Pilote Hub mutualisé Automotive / Slot Racing (PR Automotive 13 et Slot Racing 14 fusionnées, trois contrôles exécutés pour chaque dépôt).
- [ ] CI-04.4 — Pilote T2/T4 : déduplication des pushes de branche, checks agrégés ; mesures après fusion et validation des scénarios restantes.
- [ ] CI-04.5 — [Contrat de preuve compacte](docs/CI-EVIDENCE-CONTRACT.md), schéma et exemple ; collecteur opt-in Local Manager (PR 27 fusionnée, jobs macOS non confirmés lors du relevé). [ADR de preuve du checkout proposée](docs/adr/0001-ci-checkout-evidence.md) ; expérimentation, attestation fiable et synthèse humaine restantes.
- [ ] CI-04.6 — Prototype Forgejo/runner isolé dans test-cicd sur Mac Mini M4.
- [ ] CI-04.7 — Adoption graduelle Portal et autres dépôts concernés.
- [ ] CI-04.8 — Maintenance et livraison à blanc, en coordination T9.

## Principes de livraison

- Ne pas marquer une capacité comme terminée sur la seule base de sa documentation.
- Chaque jalon produit des livrables testés et une note de validation.
- Garder le noyau minimal ; profils et outils spécifiques restent optionnels.
