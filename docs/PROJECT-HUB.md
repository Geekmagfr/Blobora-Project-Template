# Project Hub — Documentation locale et vitrine

## Objectif
Chaque projet dispose d'un mini-site documentaire vivant, consultable localement et publiable comme vitrine. Le site est statique, sans base de données ni CMS. Les sources sont des fichiers Markdown et des médias versionnés.

Le générateur retenu est MkDocs avec son thème intégré. Le lanceur et les contrôles Blobora restent indépendants de ce générateur.

## Espaces et structure
```text
hub/
  public/       # vitrine, fonctions, interface, journal, médias
  internal/     # installation, exploitation, développement
mkdocs.yml
mkdocs.public.yml
requirements-hub.txt
```

La vitrine publique présente le problème traité, le public cible, les fonctions réellement disponibles, l'interface, les captures et les évolutions. L'espace interne documente installation, exploitation, maintenance, architecture et développement. Les spécifications, ADR et rapports détaillés restent dans leurs dossiers spécialisés.

## Installer et lancer
Prérequis : Python 3.11+ et MkDocs installé depuis `requirements-hub.txt`.

```sh
python3 -m pip install -r requirements-hub.txt
python3 scripts/blobora.py hub
```

Le lanceur démarre le serveur sur `127.0.0.1` uniquement, affiche l'adresse, propose l'ouverture du navigateur ou la sortie, puis arrête proprement le serveur.

## Séparation public / interne
- `mkdocs.yml` : prévisualisation locale complète, sources `hub/`, sortie `.local/hub-local/`.
- `mkdocs.public.yml` : build publiable, sources exclusivement `hub/public/`, sortie `.local/hub-public/`.
- Les deux sorties sont ignorées par Git sous `.local/`.
- Le validateur refuse les liens relatifs qui sortent de l'espace de leur audience et signale les pages/images manquantes.
- Les documents internes ne sont jamais intégrés au build public.

Le contrôle des liens ne détecte pas les secrets ou données personnelles présents dans le texte ou les médias. Une revue humaine reste obligatoire avant publication.

## Commandes
```sh
python3 scripts/blobora.py hub
python3 scripts/blobora.py hub validate
python3 scripts/blobora.py hub build-public
```

Voir [HUB-PUBLICATION.md](HUB-PUBLICATION.md) pour l'installation, la construction et la publication sur un hébergement statique.

## Maintenance
- Mettre à jour la documentation dans la même tâche que la fonction ou l'évolution concernée.
- Employer des états explicites : prévue, en cours, expérimentale, disponible, dépréciée ou retirée.
- Ne pas présenter une fonction comme disponible sans implémentation et vérification.
- Préférer les liens vers les documents d'ingénierie de référence à leur duplication.


## Identité visuelle et ligne éditoriale

Le socle MkDocs n'impose ni thème graphique ni personnalité éditoriale aux projets dérivés. Chaque projet adapte librement son identité visuelle à sa thématique, sous réserve de préserver lisibilité, accessibilité et performance.

La documentation technique interne conserve un ton formel, précis et professionnel. La vitrine publique peut adopter le ton choisi par le projet : tutoiement, humour, références geek ou culture pop, style institutionnel ou toute autre approche cohérente avec son public.

Les règles détaillées figurent dans [Identité visuelle et ligne éditoriale](HUB-STYLE-AND-EDITORIAL.md).
