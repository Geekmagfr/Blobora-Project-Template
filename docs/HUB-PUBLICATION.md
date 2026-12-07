# Construire et publier le Project Hub

## Principe de sécurité
Le site local (`mkdocs.yml`) contient les pages publiques et internes. Il est destiné à la consultation locale et ne doit jamais être publié.

Le site publiable utilise exclusivement `mkdocs.public.yml`, dont la racine documentaire est `hub/public/`. Le dossier `hub/internal/`, les dossiers `docs/`, les scripts et les configurations ne sont donc pas copiés dans le site public.

Le contrôle `python3 scripts/blobora.py hub validate` vérifie les liens et images locaux, et refuse les liens qui sortent de l'espace de chaque audience. Il ne détecte pas les secrets ou données personnelles présents dans le texte ou les médias : une revue humaine reste obligatoire.

## Préparer l'environnement
Python 3.11+ est requis.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-hub.txt
```

Sous Windows, activer avec `.venv\\Scripts\\activate`.

## Prévisualisation locale complète
```sh
python3 scripts/blobora.py hub
```

Le lanceur démarre le serveur sur `127.0.0.1`, affiche l'adresse, puis propose l'ouverture dans le navigateur ou la sortie. Le serveur est arrêté à la sortie. Le journal est conservé dans `.local/hub-server.log`.

## Vérifier et construire la version publique
```sh
python3 scripts/blobora.py hub validate
python3 scripts/blobora.py hub build-public
```

Le résultat est généré dans `.local/hub-public/`. Ce dossier contient uniquement le site statique public. Ne jamais copier ou publier `.local/hub-local/`.

## Publication sur un hébergement statique
Après revue humaine du contenu et des médias :
1. Exécuter les commandes de validation et de build.
2. Vérifier `.local/hub-public/` dans un navigateur ou un serveur statique local.
3. Vérifier droits médias, liens, versions et absence de données privées ou de secrets.
4. Publier uniquement le contenu de `.local/hub-public/` vers GitHub Pages, un stockage statique ou le répertoire public d'un serveur web.
5. Conserver la procédure et le résultat de revue dans le workflow du projet.

Aucun déploiement automatique n'est activé par ce template. La publication reste une action volontaire du mainteneur.
