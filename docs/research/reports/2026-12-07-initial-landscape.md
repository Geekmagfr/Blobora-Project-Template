# Première veille — Templates et pratiques d'ingénierie assistée par agents

- **Date de recherche :** 2026-12-07
- **Périmètre :** dépôts publics open source / libres ou dont la licence reste à vérifier ; pratiques de structuration des dépôts pour agents de programmation.
- **Statut :** repérage initial, non exhaustif. Les licences et versions doivent être vérifiées à nouveau avant toute réutilisation de code.

## Projets examinés

| Projet | Apports à étudier | Fiche |
|---|---|---|
| [swimmesberger/agentic-repo-template](https://github.com/swimmesberger/agentic-repo-template) | AGENTS.md canonique, documentation structurée, ADR, spécifications, vérificateur de cohérence | [fiche](../projects/swimmesberger-agentic-repo-template.md) |
| [Emanuel-University/ai-agent-template](https://github.com/Emanuel-University/ai-agent-template) | AGENTS.md concis, documentation comme mémoire, specs, contrôle rapide | [fiche](../projects/emanuel-ai-agent-template.md) |
| [librecosta/agent-engineering-template](https://github.com/librecosta/agent-engineering-template) | Référentiel d'ingénierie pour agents, contexte durable, vérifications reproductibles | [fiche](../projects/librecosta-agent-engineering-template.md) |
| [agentic-templates/repo-template](https://github.com/agentic-templates/repo-template) | Workflow issue/branche/PR, documentation générique, hooks et vérifications | [fiche](../projects/agentic-templates-repo-template.md) |

Autres références utiles :
- [Standard AGENTS.md](https://agents.md/) — convention d'instructions communes aux agents.
- [REUSE Specification](https://reuse.software/spec/) — structuration des informations de copyright et licence par fichier.
- [REUSE FAQ](https://reuse.software/faq/) — précisions d'application.
- [OpenSSF Scorecard](https://github.com/ossf/scorecard) — contrôles automatisés de pratiques de sécurité de dépôts.
- [GitHub — créer un dépôt depuis un template](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template).

## Enseignements retenus pour Blobora

1. Un fichier d'instructions canonique et des adaptateurs légers réduisent la dérive entre agents.
2. Le dépôt doit être la mémoire durable : décisions, spécifications, recherches, procédures et état du projet sont versionnés.
3. Les documents spécialisés sont chargés à la demande (divulgation progressive) plutôt que copiés dans un prompt géant.
4. Les règles importantes gagnent à être contrôlées mécaniquement lorsqu'un test fiable est possible.
5. Le workflow doit comporter des étapes vérifiables et des points de validation humaine.
6. Les scripts locaux doivent réduire le bruit et produire des rapports concis.
7. Le présent template ajoute un axe transversal de réutilisation inter-domaines : paramétrique, générique, modulaire, avec un garde-fou contre la sur-ingénierie.
8. Il ajoute également un Project Hub statique, local-first, utilisable comme documentation opérationnelle et vitrine publique.

## Limites de cette veille

- Ce repérage n'est pas un audit complet des dépôts.
- Les licences ne sont pas déclarées compatibles tant qu'elles n'ont pas été vérifiées à la source.
- Aucune copie de code n'est autorisée par cette veille.
- Les projets doivent être réévalués au moment où une idée, un outil ou un composant est envisagé.
