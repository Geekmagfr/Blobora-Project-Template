# Blobora Project Template

**Un socle générique pour concevoir, développer, documenter et maintenir des projets avec des agents IA.**

Ce dépôt définit une méthode reproductible, indépendante d'un langage, d'un framework, d'un fournisseur d'IA ou d'un éditeur. Il vise les projets logiciels, web, mobiles, embarqués, électroniques, mécaniques, CAO/3D et infrastructures.

## Notre ambition

- Donner aux agents IA des règles précises, vérifiables et non contradictoires.
- Conserver la mémoire du projet dans Git.
- Étudier l'existant avant de réinventer et archiver les projets similaires avec leurs liens, licences, versions et enseignements.
- Privilégier les conceptions paramétriques, génériques, modulaires et réutilisables, sans abstraction prématurée.
- Déléguer les opérations déterministes à des outils locaux pour économiser le contexte et les tokens, sans sacrifier la qualité.
- Maintenir une documentation vivante et un Project Hub local, publiable comme site vitrine.
- Garder l'humain responsable des décisions importantes, validations et fusions.

## Démarrage

1. Utiliser **Use this template** pour créer un nouveau dépôt.
2. Lire [AGENTS.md](AGENTS.md), puis [la gouvernance des agents](docs/AGENT-GOVERNANCE.md).
3. Adapter les fichiers au projet : nom, objectifs, périmètre, licence, technologies et contraintes, notamment `.blobora-environment.json`.
4. Rechercher les solutions open source similaires et archiver les résultats pertinents dans `docs/research/`.
5. Définir exigences, architecture et critères d'acceptation avant l'implémentation.
6. Maintenir le Project Hub et les dossiers d'exploitation au fil du développement.

## Documents essentiels

| Sujet | Document |
|---|---|
| Règles normatives des agents | [AGENTS.md](AGENTS.md) |\n| Contrat de collaboration humain / IA | [docs/COLLABORATION-CONTRACT.md](docs/COLLABORATION-CONTRACT.md) |
| Principes de conception | [docs/PRINCIPLES.md](docs/PRINCIPLES.md) |
| Qualification architecturale et choix du dépôt | [docs/ARCHITECTURE-PLACEMENT.md](docs/ARCHITECTURE-PLACEMENT.md) |
| Gouvernance IA | [docs/AGENT-GOVERNANCE.md](docs/AGENT-GOVERNANCE.md) |
| Recherche et archivage | [docs/RESEARCH-AND-REUSE.md](docs/RESEARCH-AND-REUSE.md) |
| Mémoire des idées, de la veille et des décisions | [docs/IDEAS-AND-KNOWLEDGE.md](docs/IDEAS-AND-KNOWLEDGE.md) |
| Modèle de registre des idées | [docs/IDEAS-REGISTER-TEMPLATE.md](docs/IDEAS-REGISTER-TEMPLATE.md) |
| Licences et provenance | [docs/LICENSING.md](docs/LICENSING.md) |
| Outils locaux | [docs/LOCAL-TOOLING.md](docs/LOCAL-TOOLING.md) |
| Workflow d'ingénierie et modèles | [docs/ENGINEERING-WORKFLOW.md](docs/ENGINEERING-WORKFLOW.md) |
| Project Hub | [docs/PROJECT-HUB.md](docs/PROJECT-HUB.md) |
| Publication du Hub | [docs/HUB-PUBLICATION.md](docs/HUB-PUBLICATION.md) |
| Workflow de livraison | [docs/WORKFLOW.md](docs/WORKFLOW.md) |
| Profils spécialisés | [profiles/README.md](profiles/README.md) |
| Manifeste des besoins d'environnement | [docs/ENVIRONMENT-MANIFEST.md](docs/ENVIRONMENT-MANIFEST.md) |
| Stratégie de validation continue (CI) | [docs/CI-STRATEGY.md](docs/CI-STRATEGY.md) |
| Audit et consolidation CI/CD transversale | [docs/CI-TRANSVERSAL-AUDIT.md](docs/CI-TRANSVERSAL-AUDIT.md) |
| Contrat déclaratif du catalogue de validations | [docs/CI-VALIDATION-CONTRACT.md](docs/CI-VALIDATION-CONTRACT.md) |
| Schéma du catalogue de validations | [schemas/validation-catalog.schema.json](schemas/validation-catalog.schema.json) |
| Adaptateurs d'agents | [docs/AGENT-ADAPTERS.md](docs/AGENT-ADAPTERS.md) |
| Audits par écosystème | [docs/ECOSYSTEM-AUDITS.md](docs/ECOSYSTEM-AUDITS.md) |
| Sécurité et cycle de vie des composants | [docs/DEPENDENCY-LIFECYCLE.md](docs/DEPENDENCY-LIFECYCLE.md) |
| API et interopérabilité | [docs/API-INTEROPERABILITY.md](docs/API-INTEROPERABILITY.md) |
| Roadmap | [ROADMAP.md](ROADMAP.md) |

## Outils locaux

Prérequis : Python 3.11+. Aucun paquet Python externe requis pour les outils T1/T2.

    python3 scripts/blobora.py status
    python3 scripts/blobora.py inventory
    python3 scripts/blobora.py context AGENTS.md docs
    python3 scripts/blobora.py validate
    python3 scripts/blobora.py check

Pour exécuter les contrôles déclarés dans `.blobora.toml`, ajouter explicitement `--execute`. Les rapports sont écrits uniquement sous `.local/`. Voir [docs/LOCAL-TOOLING.md](docs/LOCAL-TOOLING.md).

## Profils spécialisés et initialisation

Lister les domaines disponibles puis initialiser le projet :

    python3 scripts/blobora.py profile list
    python3 scripts/blobora.py project init --name "Mon projet" --description "Description courte" --profiles android,embedded

Le mode interactif est disponible avec `python3 scripts/blobora.py project init`. Le générateur écrit uniquement `.blobora-project.json` et `docs/PROJECT-PROFILE.md`, refuse les écrasements sans `--force` et ne modifie pas le code existant. Voir [profiles/README.md](profiles/README.md).

## Project Hub

Installer la dépendance facultative et lancer la prévisualisation locale :

    python3 -m pip install -r requirements-hub.txt
    python3 scripts/blobora.py hub

Pour vérifier ou générer uniquement le site publiable :

    python3 scripts/blobora.py hub validate
    python3 scripts/blobora.py hub build-public

Le build public utilise exclusivement `hub/public/` et sort dans `.local/hub-public/`. Lire [la procédure de publication](docs/HUB-PUBLICATION.md) avant toute mise en ligne.

## État du template

Une fonctionnalité décrite n'est pas réputée disponible tant qu'un outil fonctionnel et vérifié n'existe pas. Le Project Hub T4 fournit désormais un générateur, un lanceur local, un validateur et un build public séparé.

## Licence et identité de marque

Le code de ce template est distribué sous **GNU Affero General Public License v3 (AGPLv3)**, comme Blobora Portal ; voir [LICENSE](LICENSE). Les noms et logos Blobora restent distincts de la licence du code : les forks doivent choisir leur propre nom et leur propre identité visuelle. Voir [TRADEMARKS.md](TRADEMARKS.md).
