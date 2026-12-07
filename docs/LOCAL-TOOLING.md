# Outils locaux et réduction du contexte IA

## Objectif
Réduire les tokens et le bruit transmis aux agents en exécutant localement les opérations déterministes, tout en conservant aux agents les tâches qui nécessitent compréhension, raisonnement et arbitrage.

La réduction du contexte ne doit jamais conduire à supprimer des tests, ignorer des erreurs ou dégrader la revue.

## Répartition

### Agent IA
Compréhension du besoin ; recherche et comparaison ; conception, architecture et décisions ; implémentation ; analyse des échecs ; revue critique et synthèse.

### Outils locaux
Inventaire des fichiers et métadonnées ; recherche exacte et extraction ciblée ; formatage, lint, compilation et tests ; validation de schémas et de liens ; génération de documentation, index et artefacts ; calculs répétitifs ; inventaire dépendances/licences/SBOM ; rapports synthétiques.

## T1 — Recherche et provenance

Le premier outil commun est scripts/t1.py (Python 3.11+, bibliothèque standard uniquement) :

| Commande | Fonction | Écriture |
|---|---|---|
| python3 scripts/t1.py validate | Valide les fiches machine-readable et le registre tiers | Non |
| python3 scripts/t1.py index-research | Affiche l'index des recherches | Non |
| python3 scripts/t1.py index-research --write | Génère docs/research/INDEX.md | Oui, explicitement |
| python3 scripts/t1.py inventory | Résumé des manifestes et déclarations de licence | Non |
| python3 scripts/t1.py inventory --json | Inventaire détaillé sur stdout | Non |
| python3 scripts/t1.py inventory --write | Écrit le rapport local | Oui, dans .local/ |

L'inventaire générique repère des fichiers manifestes connus et des déclarations SPDX. Il n'analyse pas les graphes de dépendances, ne résout pas les versions transitives et ne juge pas la compatibilité juridique. Utiliser les outils natifs de l'écosystème et/ou un scanner spécialisé pour un audit complet.

## Contrat de chaque outil

Préciser objectif, périmètre, entrées/sorties, codes de retour, prérequis, plateformes, effets de bord, fichiers lisibles/modifiables, comportement en erreur, tests et exemples.

Privilégier outils portables et dépendances minimales. Python standard library peut servir de base aux utilitaires génériques, mais aucun langage n'est imposé au produit développé.

## Sécurité par défaut

- Lecture seule par défaut.
- Aucun accès réseau implicite.
- Aucun secret dans arguments, rapports ou logs.
- Pas de suppression ni modification des sources métier sans option explicite.
- Mode simulation pour les opérations d'écriture.
- Limiter les chemins traités au dépôt courant, sauf autorisation.
- Ignorer dossiers générés, caches, secrets et gros artefacts selon configuration versionnée.
- Rapports détaillés dans .local/, ignoré par Git ; résumé compact retourné à l'agent.

## Docker : uniquement à la demande d'isolation

Ne pas créer un conteneur pour un script Python standard library ou une commande déjà disponible sur l'hôte. Utiliser Docker lorsqu'un outil tiers lourd, une version exacte ou un environnement isolé le justifie. Documenter alors l'image et sa version, les volumes, les accès réseau, les permissions et les sorties. Éviter :latest pour les contrôles reproductibles.

## Boucle de travail

1. L'agent choisit un contrôle pertinent.
2. L'outil local s'exécute avec paramètres explicites.
3. Il retourne code de sortie et rapport JSON ou Markdown compact.
4. L'agent lit le résumé puis examine les détails nécessaires.
5. L'agent interprète les anomalies et décide.
6. Les contrôles sont rejoués après correction.

Les outils ne décident pas seuls qu'une architecture, licence ou modification métier est acceptable.

## Portabilité et mesure

Prévoir des points d'entrée macOS, Linux et Windows lorsque pertinent. Éviter shell particulier, chemins absolus, hypothèses d'environnement et constructions non portables. Documenter les plateformes réellement testées.

Suivre temps d'exécution, taille des rapports, fichiers analysés et anomalies détectées. Optimiser le volume de contexte sans masquer les preuves nécessaires.
