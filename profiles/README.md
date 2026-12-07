# Profils spécialisés Blobora

Les profils ajoutent des consignes métier et techniques au contrat commun. Ils sont **optionnels et cumulables** : choisir uniquement ceux qui correspondent au périmètre réel du projet.

## Profils disponibles

| Identifiant | Domaine |
|---|---|
| `software` | Logiciel généraliste |
| `web` | Web |
| `android` | Android |
| `embedded` | Systèmes embarqués |
| `electronics` | Électronique |
| `cad3d` | CAO / 3D |
| `infrastructure` | Infrastructure |

## Activation dans un dépôt créé depuis le template

```sh
python3 scripts/blobora.py profile list
python3 scripts/blobora.py project init
```

Le mode interactif demande le nom, une description et les profils. En CI ou en mode non interactif, fournir les options :

```sh
python3 scripts/blobora.py project init --name "Mon projet" --description "Description courte" --profiles android,embedded
```

Le générateur écrit uniquement `.blobora-project.json` et `docs/PROJECT-PROFILE.md`. Il refuse d'écraser une configuration existante, sauf avec `--force`. Les fichiers d'entrée du template et le code du projet ne sont jamais modifiés.

## Adapter ou ajouter un profil

Chaque profil est un fichier Markdown autonome. Mettre à jour `catalog.json` et ajouter un test de cohérence si un profil est ajouté. Un profil doit apporter des exigences de domaine, questions de conception, vérifications et livrables documentaires concrets.

Ne pas placer de secrets, valeurs de configuration réelles ou instructions contradictoires au contrat commun dans un profil.

## Règles d'usage

- Les profils sélectionnés sont consignés dans `.blobora-project.json`.
- `docs/PROJECT-PROFILE.md` est une synthèse générée et versionnable, lue par les agents.
- Les profils ne remplacent ni les spécifications ni les ADR du projet.
- Ne pas activer un profil « par précaution » si son domaine n'est pas concerné.
- Plusieurs profils sont possibles ; documenter les frontières et interfaces entre domaines.
