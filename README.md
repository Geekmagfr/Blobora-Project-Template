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
3. Adapter les fichiers au projet : nom, objectifs, périmètre, licence, technologies et contraintes.
4. Rechercher les solutions open source similaires et archiver les résultats pertinents dans `docs/research/`.
5. Définir exigences, architecture et critères d'acceptation avant l'implémentation.
6. Maintenir le Project Hub et les dossiers d'exploitation au fil du développement.

## Documents essentiels

| Sujet | Document |
|---|---|
| Règles normatives des agents | [AGENTS.md](AGENTS.md) |
| Principes de conception | [docs/PRINCIPLES.md](docs/PRINCIPLES.md) |
| Gouvernance IA | [docs/AGENT-GOVERNANCE.md](docs/AGENT-GOVERNANCE.md) |
| Recherche et archivage | [docs/RESEARCH-AND-REUSE.md](docs/RESEARCH-AND-REUSE.md) |
| Licences et provenance | [docs/LICENSING.md](docs/LICENSING.md) |
| Outils locaux | [docs/LOCAL-TOOLING.md](docs/LOCAL-TOOLING.md) |
| Project Hub | [docs/PROJECT-HUB.md](docs/PROJECT-HUB.md) |
| Workflow | [docs/WORKFLOW.md](docs/WORKFLOW.md) |
| Roadmap | [ROADMAP.md](ROADMAP.md) |

## Outils T1

Le premier utilitaire local est disponible, sans dépendance Python externe :

    python3 scripts/t1.py validate
    python3 scripts/t1.py index-research
    python3 scripts/t1.py inventory

Les commandes qui écrivent nécessitent une option explicite (--write). Voir [docs/research/README.md](docs/research/README.md).

## État du template

Ce dépôt formalise d'abord les règles et contrats de fonctionnement. Les scripts, le lanceur Project Hub et les profils spécialisés seront ajoutés par étapes, avec tests et validation. Une fonctionnalité décrite n'est pas réputée implémentée tant qu'un outil fonctionnel et vérifié n'existe pas.

## Licence et identité de marque

Le code de ce template est distribué sous **GNU Affero General Public License v3 (AGPLv3)**, comme Blobora Portal ; voir [LICENSE](LICENSE). Les noms et logos Blobora restent distincts de la licence du code : les forks doivent choisir leur propre nom et leur propre identité visuelle. Voir [TRADEMARKS.md](TRADEMARKS.md).
