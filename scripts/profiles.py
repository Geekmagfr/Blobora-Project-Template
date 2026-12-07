#!/usr/bin/env python3
"""Project profiles and safe first-time project initialization."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE_DIR = ROOT / "profiles"
CATALOG = PROFILE_DIR / "catalog.json"
CONFIG = ROOT / ".blobora-project.json"
PROFILE_OUTPUT = ROOT / "docs" / "PROJECT-PROFILE.md"

def load_catalog(root=ROOT):
    profile_dir = root / "profiles"
    data = json.loads((profile_dir / "catalog.json").read_text(encoding="utf-8"))
    profiles = {}
    for item in data.get("profiles", []):
        pid = item.get("id")
        if not isinstance(pid, str) or not pid or pid in profiles:
            raise ValueError("Identifiant de profil absent ou dupliqué.")
        path = (profile_dir / item["file"]).resolve()
        if path.parent != profile_dir.resolve() or not path.is_file():
            raise ValueError(f"Fichier de profil invalide : {item.get('file')}")
        profiles[pid] = {**item, "path": path}
    return profiles

def parse_profiles(raw, catalog):
    selected = [part.strip() for part in raw.split(",") if part.strip()]
    if len(selected) != len(set(selected)):
        raise ValueError("Un même profil ne peut être sélectionné deux fois.")
    unknown = sorted(set(selected) - set(catalog))
    if unknown:
        raise ValueError("Profils inconnus : " + ", ".join(unknown))
    return selected

def render_profile(name, description, selected, catalog):
    lines = [
        "# Profil actif du projet", "",
        f"**Projet :** {name}", "",
        f"**Description :** {description or 'À compléter'}", "",
        "**Profils activés :** " + (", ".join(f"`{p}`" for p in selected) if selected else "aucun profil spécialisé"), "",
        "> Document généré par `python3 scripts/blobora.py project init`. Modifier la sélection via le CLI ; modifier les règles dans `profiles/`.", "",
        "## Consignes spécialisées", ""
    ]
    if not selected:
        lines.extend(["Aucun profil spécialisé n'est activé. Le contrat générique de `AGENTS.md` s'applique.", ""])
    for pid in selected:
        lines.extend([f"## {catalog[pid]['title']}", "", catalog[pid]["path"].read_text(encoding="utf-8").strip(), ""])
    lines.extend(["## Règle de priorité", "", "Le profil complète le contrat commun ; en cas de contradiction, `AGENTS.md` prévaut. Les spécifications et ADR approuvées du projet précisent ensuite les choix concrets.", ""])
    return "
".join(lines)

def save_project(name, description, selected, force=False, root=ROOT):
    config_path = root / ".blobora-project.json"
    profile_output = root / "docs" / "PROJECT-PROFILE.md"
    catalog = load_catalog(root)
    if config_path.exists() and not force:
        raise FileExistsError(".blobora-project.json existe déjà ; utiliser --force pour le remplacer.")
    config = {"schema_version": 1, "name": name, "description": description,
              "profiles": selected, "profile_source": "profiles/catalog.json"}
    profile_doc = render_profile(name, description, selected, catalog)
    profile_output.parent.mkdir(parents=True, exist_ok=True)
    # Validate both destinations before writing; never overwrite existing project config without --force.
    if profile_output.exists() and not force:
        raise FileExistsError("docs/PROJECT-PROFILE.md existe déjà ; utiliser --force pour le remplacer.")
    CONFIG.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "
", encoding="utf-8")
    PROFILE_OUTPUT.write_text(profile_doc, encoding="utf-8")
    return config

def cmd_list(_):
    for pid, item in load_catalog().items():
        print(f"{pid:16} {item['title']} — {item.get('summary', '')}")
    return 0

def cmd_show(args):
    catalog = load_catalog()
    if args.profile not in catalog:
        raise ValueError(f"Profil inconnu : {args.profile}")
    print(catalog[args.profile]["path"].read_text(encoding="utf-8"), end="")
    return 0

def cmd_init(args):
    name = args.name
    description = args.description
    raw_profiles = args.profiles
    if not name:
        if not sys.stdin.isatty():
            raise ValueError("--name est obligatoire en mode non interactif.")
        name = input("Nom du projet : ").strip()
    if not description:
        if sys.stdin.isatty():
            description = input("Description courte : ").strip()
        else:
            description = ""
    if raw_profiles is None:
        if sys.stdin.isatty():
            print("Profils disponibles : " + ", ".join(load_catalog()))
            raw_profiles = input("Profils (séparés par des virgules, vide = aucun) : ").strip()
        else:
            raw_profiles = ""
    if not name:
        raise ValueError("Le nom du projet ne peut pas être vide.")
    selected = parse_profiles(raw_profiles, load_catalog())
    config = save_project(name, description, selected, args.force)
    print(f"Projet initialisé : {config['name']}")
    print("Profils : " + (", ".join(selected) if selected else "aucun"))
    print("Fichiers créés : .blobora-project.json, docs/PROJECT-PROFILE.md")
    print("Aucun fichier de code ou de configuration existant n'a été modifié.")
    return 0

def build_parser():
    parser = argparse.ArgumentParser(description="Profils spécialisés et initialisation du projet.")
    sub = parser.add_subparsers(dest="action", required=True)
    p = sub.add_parser("list")
    p.set_defaults(func=cmd_list)
    p = sub.add_parser("show")
    p.add_argument("profile")
    p.set_defaults(func=cmd_show)
    p = sub.add_parser("init")
    p.add_argument("--name")
    p.add_argument("--description", default="")
    p.add_argument("--profiles", help="Liste séparée par des virgules ; vide pour aucun profil.")
    p.add_argument("--force", action="store_true", help="Autoriser le remplacement des deux fichiers générés.")
    p.set_defaults(func=cmd_init)
    return parser

def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"ERREUR: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
