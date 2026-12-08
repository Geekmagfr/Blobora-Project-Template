# Registre des recherches

Ce répertoire conserve la mémoire des recherches d'existant et des décisions de réutilisation. Il complète le registre des idées du projet (voir [Gouvernance de la mémoire des idées et des connaissances](../IDEAS-AND-KNOWLEDGE.md)).

- projects/ : fiches individuelles des projets et composants étudiés.
- reports/ : synthèses datées d'un état de l'art ou d'une comparaison.
- INDEX.md : index généré des fiches archivées.
- third-party-components.json : registre machine-readable des composants effectivement intégrés.
- PROJECT-RECORD-TEMPLATE.md : modèle de fiche qualitative.
- PROJECT-METADATA-TEMPLATE.json : modèle de métadonnées machine-readable.
- THIRD-PARTY-REGISTRY-TEMPLATE.json : modèle du registre tiers.

## Règles

- Archiver les candidats pertinents, y compris ceux écartés lorsqu'ils éclairent une décision.
- Toujours conserver un lien vers la source officielle et la date de consultation.
- Ajouter une version ou un commit précis lorsque l'analyse porte sur un état déterminé du code.
- Marquer explicitement les informations inconnues ou non vérifiées.
- Refaire une vérification avant toute intégration effective.
- Distinguer les projets simplement étudiés des composants réellement intégrés : seul le second cas entre dans le registre tiers.
- Ne jamais transformer une détection automatisée en autorisation juridique.
- Relier la fiche détaillée à l'entrée correspondante du registre des idées/ressources, si le projet en maintient un.

## Commandes locales

Depuis la racine du dépôt :

    python3 scripts/t1.py validate
    python3 scripts/t1.py index-research
    python3 scripts/t1.py index-research --write
    python3 scripts/t1.py inventory
    python3 scripts/t1.py inventory --write

Le mode par défaut est en lecture seule. Les écritures sont explicites ; les rapports locaux sont placés dans .local/, ignoré par Git.

Un index est une vue synthétique. Les fiches Markdown restent la référence pour les analyses, liens, limites et décisions.
