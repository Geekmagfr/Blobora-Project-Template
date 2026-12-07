#!/usr/bin/env python3
"""Project profiles and safe first-time project initialization."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_catalog(root: Path = ROOT) -> dict:
    profile_dir = root / "profiles"
    data = json.loads((profile_dir / "catalog.json").read_text(encoding="utf-8"))
    profiles = {}
    for item in data.get("profiles", []):
        profile_id = item.get("id")
        if not isinstance(profile_id, str) or not profile_id or profile_id in profiles:
            raise ValueError("Identifiant de profil absent ou dupliqué.")
        relative = Path(item["file"])
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError(f"Chemin de profil invalide : {item.get('file')}")
        path = (profile_dir / relative).resolve()
        if path.parent != profile_dir.resolve() or not path.is_file():
            raise ValueError(f"Fichier de profil invalide : {item.get('file')}")
        profiles[profile_id] = {**item, "path": path}
    return profiles


def parse_profiles(raw: str, catalog: dict) -> list[str]:
    selected = [part.strip() for part in raw.split(",") if part.strip()]
    if len(selected) != len(set(selected)):
        raise ValueError("Un même profil ne peut pas être sélectionné deux fois.")
    unknown = sorted(set(selected) - set(catalog))
    if unknown:
        raise ValueError("Profils inconnus : " + ", ".join(unknown))
    return selected


def render_profile(name: str, description: str, selected: list[str], catalog: dict) -> str:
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
    for profile_id in selected:
        lines.extend([f"## {catalog[profile_id]['title']}", "", catalog[profile_id]["path"].read_text(encoding="utf-8").strip(), ""])
    lines.extend([
        "## Règle de priorité", "",
        "Le profil complète le contrat commun ; en cas de contradiction, `AGENTS.md` prévaut. Les spécifications et ADR approuvées du projet précisent ensuite les choix concrets.", ""
    ])
    return "\n".join(lines)


def save_project(name: str, description: str, selected: list[str], force: bool = False, root: Path = ROOT) -> dict:
    config_path = root / ".blobora-project.json"
    profile_output = root / "docs" / "PROJECT-PROFILE.md"
    catalog = load_catalog(root)
    if not name.strip():
        raise ValueError("Le nom du projet ne peut pas être vide.")
    if config_path.exists() and not force:
        raise FileExistsError(".blobora-project.json existe déjà ; utiliser --force pour le remplacer.")
    if profile_output.exists() and not force:
        raise FileExistsError("docs/PROJECT-PROFILE.md existe déjà ; utiliser --force pour le remplacer.")
    config = {
        "schema_version": 1,
        "name": name.strip(),
        "description": description.strip(),
        "profiles": selected,
        "profile_source": "profiles/catalog.json"
    }
    profile_doc = render_profile(config["name"], config["description"], selected, catalog)
    profile_output.parent.mkdir(parents=True, exist_ok=True)
    config_path.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    profile_output.write_text(profile_doc, encoding="utf-8")
    return config


def cmd_list(_args):
    for profile_id, item in load_catalog().items():
        print(f"{profile_id:16} {item['title']} — {item.get('summary', '')}")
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
    if not description and sys.stdin.isatty():
        description = input("Description courte : ").strip()
    if raw_profiles is None:
        if sys.stdin.isatty():
            print("Profils disponibles : " + ", ".join(load_catalog()))
            raw_profiles = input("Profils (séparés par des virgules, vide = aucun) : ").strip()
        else:
            raw_profiles = ""
    if not name or not name.strip():
        raise ValueError("Le nom du projet ne peut pas être vide.")
    catalog = load_catalog()
    selected = parse_profiles(raw_profiles, catalog)
    config = save_project(name, description, selected, args.force)
    print(f"Projet initialisé : {config['name']}")
    print("Profils : " + (", ".join(selected) if selected else "aucun"))
    print("Fichiers créés : .blobora-project.json, docs/PROJECT-PROFILE.md")
    print("Aucun fichier de code ou de configuration existant n'a été modifié.")
    return 0


def build_parser():
    parser = argparse.ArgumentParser(description="Profils spécialisés et initialisation du projet.")
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("list").set_defaults(func=cmd_list)
    show = sub.add_parser("show")
    show.add_argument("profile")
    show.set_defaults(func=cmd_show)
    init = sub.add_parser("init")
    init.add_argument("--name")
    init.add_argument("--description", default="")
    init.add_argument("--profiles", help="Liste séparée par des virgules ; vide pour aucun profil.")
    init.add_argument("--force", action="store_true", help="Autoriser le remplacement des deux fichiers générés.")
    init.set_defaults(func=cmd_init)
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except (OSError, ValueError, KeyError, json.JSONDecodeError, FileExistsError) as exc:
        print(f"ERREUR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
