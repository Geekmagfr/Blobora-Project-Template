#!/usr/bin/env python3
"""Blobora local CLI: deterministic, offline-first repository assistance (Python 3.11+)."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tomllib
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / ".blobora.toml"
LOCAL = ROOT / ".local"
IGNORED_DIRS = {".git", ".local", ".cache", ".venv", "venv", "node_modules", "vendor", "dist", "build", "__pycache__"}
SENSITIVE_NAMES = {".env", ".env.local", ".env.production", ".npmrc", ".pypirc", ".netrc", "id_rsa", "id_ed25519", "credentials.json", "secrets.json", "token.json"}
TEXT_SUFFIXES = {".md", ".txt", ".rst", ".py", ".js", ".jsx", ".ts", ".tsx", ".json", ".toml", ".yaml", ".yml", ".xml", ".html", ".css", ".scss", ".sh", ".bash", ".zsh", ".ps1", ".bat", ".cmd", ".java", ".kt", ".go", ".rs", ".c", ".h", ".cpp", ".hpp", ".cs", ".php", ".rb", ".swift", ".dart", ".sql", ".ini", ".cfg", ".conf", ".properties", ".gradle", ".mk", ".cmake"}
SECRET_ASSIGNMENT = re.compile(r"(?i)(api[_-]?key|access[_-]?token|client[_-]?secret|password|passwd)(\s*[:=]\s*)([^\s#]+)")
SECRET_TOKEN = re.compile(r"(?i)(gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})")

class BloboraError(Exception):
    pass

def relpath(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()

def safe_path(raw: str) -> Path:
    candidate = (ROOT / raw).resolve()
    try:
        candidate.relative_to(ROOT.resolve())
    except ValueError as exc:
        raise BloboraError(f"Chemin hors du dépôt refusé : {raw}") from exc
    if not candidate.exists():
        raise BloboraError(f"Chemin introuvable : {raw}")
    if any(part in IGNORED_DIRS for part in candidate.relative_to(ROOT).parts):
        raise BloboraError(f"Chemin exclu du périmètre : {raw}")
    return candidate

def is_sensitive(path: Path) -> bool:
    name = path.name.lower()
    return name in SENSITIVE_NAMES or name.startswith(".env.") or name.endswith((".pem", ".key", ".p12", ".pfx")) or any(part.lower() in {"credentials", ".aws"} for part in path.parts)

def iter_files(paths: list[Path]):
    seen: set[Path] = set()
    for path in paths:
        for item in (path.rglob("*") if path.is_dir() else [path]):
            if not item.is_file() or item in seen:
                continue
            if any(part in IGNORED_DIRS for part in item.relative_to(ROOT).parts):
                continue
            seen.add(item)
            yield item

def load_config() -> dict[str, Any]:
    if not CONFIG.exists():
        return {"checks": []}
    try:
        with CONFIG.open("rb") as stream:
            data = tomllib.load(stream)
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise BloboraError(f"Configuration invalide ({relpath(CONFIG)}) : {exc}") from exc
    checks = data.get("checks", [])
    if not isinstance(checks, list):
        raise BloboraError("La clé checks doit être une liste de tables [[checks]].")
    for index, check in enumerate(checks):
        if not isinstance(check, dict) or not isinstance(check.get("name"), str):
            raise BloboraError(f"Contrôle #{index + 1} : name manquant ou invalide.")
        command = check.get("command")
        if not isinstance(command, list) or not command or not all(isinstance(x, str) and x for x in command):
            raise BloboraError(f"Contrôle {check['name']} : command doit être une liste d'arguments non vide.")
        timeout = check.get("timeout_seconds", 120)
        if not isinstance(timeout, int) or timeout < 1 or timeout > 3600:
            raise BloboraError(f"Contrôle {check['name']} : timeout_seconds doit être entre 1 et 3600.")
    return data

def write_local(relative: str, content: str) -> None:
    requested = Path(relative)
    if requested.is_absolute() or ".." in requested.parts:
        raise BloboraError("Le chemin du rapport doit rester relatif à .local/.")
    target = (LOCAL / requested).resolve()
    try:
        target.relative_to(LOCAL.resolve())
    except ValueError as exc:
        raise BloboraError("Les rapports ne peuvent être écrits que sous .local/.") from exc
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    print(f"Rapport écrit : {relpath(target)}")

def redact(content: str) -> str:
    content = SECRET_ASSIGNMENT.sub(lambda m: m.group(1) + m.group(2) + "[REDACTED]", content)
    return SECRET_TOKEN.sub("[REDACTED_TOKEN]", content)

def command_status(_: argparse.Namespace) -> int:
    config = load_config()
    print(json.dumps({
        "tool": "Blobora CLI", "version": "0.1.0", "python": sys.version.split()[0],
        "repository": str(ROOT), "config": relpath(CONFIG) if CONFIG.exists() else None,
        "configured_checks": len(config.get("checks", [])), "reports": relpath(LOCAL),
        "network_access": "none", "check_execution": "requires --execute",
    }, indent=2, ensure_ascii=False))
    return 0

def command_inventory(args: argparse.Namespace) -> int:
    roots = [safe_path(p) for p in args.paths] if args.paths else [ROOT]
    rows = []
    for path in iter_files(roots):
        if is_sensitive(path):
            continue
        try:
            rows.append({"path": relpath(path), "bytes": path.stat().st_size, "suffix": path.suffix.lower()})
        except OSError:
            continue
    rows.sort(key=lambda x: x["path"])
    report = {"schema_version": 1, "generated_at": datetime.now(timezone.utc).isoformat(),
              "files": rows, "summary": {"files": len(rows), "bytes": sum(x["bytes"] for x in rows)},
              "excluded_directories": sorted(IGNORED_DIRS), "sensitive_files_excluded": True}
    output = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        write_local(args.output, output)
    else:
        print(output, end="")
    return 0

def changed_paths() -> list[Path]:
    try:
        diff = subprocess.run(["git", "-C", str(ROOT), "diff", "--name-only", "HEAD"],
                              capture_output=True, text=True, timeout=15, check=True)
        untracked = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--others", "--exclude-standard"],
                                   capture_output=True, text=True, timeout=15, check=True)
    except (OSError, subprocess.SubprocessError) as exc:
        raise BloboraError(f"Impossible de détecter les fichiers modifiés avec Git : {exc}") from exc
    result = []
    for name in sorted(set(diff.stdout.splitlines()) | set(untracked.stdout.splitlines())):
        try:
            path = safe_path(name)
        except BloboraError:
            continue
        if path.is_file():
            result.append(path)
    return result

def command_context(args: argparse.Namespace) -> int:
    paths = changed_paths() if args.changed else [safe_path(p) for p in args.paths]
    if not paths:
        raise BloboraError("Aucun fichier sélectionné. Fournir des chemins ou utiliser --changed.")
    total, included, skipped, chunks = 0, [], [], []
    for path in iter_files(paths):
        name = relpath(path)
        if is_sensitive(path):
            skipped.append({"path": name, "reason": "fichier sensible"})
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name not in {"Dockerfile", "Makefile", "LICENSE", "AGENTS.md", "CLAUDE.md"}:
            skipped.append({"path": name, "reason": "type de fichier non pris en charge"})
            continue
        try:
            raw = path.read_bytes()
            if b"\x00" in raw:
                skipped.append({"path": name, "reason": "contenu binaire"})
                continue
            content = raw.decode("utf-8")
        except (OSError, UnicodeDecodeError):
            skipped.append({"path": name, "reason": "lecture UTF-8 impossible"})
            continue
        if len(raw) > args.max_file_bytes:
            skipped.append({"path": name, "reason": "budget par fichier dépassé"})
            continue
        if total + len(raw) > args.max_total_bytes:
            skipped.append({"path": name, "reason": "budget total atteint"})
            continue
        content = redact(content)
        chunks.append(f"\n--- BEGIN {name} ({len(raw)} bytes) ---\n{content.rstrip()}\n--- END {name} ---\n")
        total += len(raw)
        included.append({"path": name, "bytes": len(raw)})
    header = {"generated_at": datetime.now(timezone.utc).isoformat(), "files_included": len(included),
              "files_skipped": len(skipped), "bytes_included": total,
              "limits": {"per_file": args.max_file_bytes, "total": args.max_total_bytes},
              "warning": "Redaction heuristique uniquement : inspecter avant tout partage externe."}
    report = "# Blobora context bundle\n\n" + json.dumps(header, ensure_ascii=False) + "\n" + "".join(chunks)
    if args.output:
        write_local(args.output, report)
    else:
        print(report, end="")
    print(json.dumps({"included": included, "skipped": skipped}, ensure_ascii=False), file=sys.stderr)
    return 0

def command_validate(_: argparse.Namespace) -> int:
    errors, warnings, json_count, markdown_count = [], [], 0, 0
    for path in iter_files([ROOT]):
        if is_sensitive(path):
            continue
        if path.suffix.lower() == ".json":
            json_count += 1
            try:
                json.loads(path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
                errors.append(f"{relpath(path)} : JSON invalide ({exc})")
        elif path.suffix.lower() == ".md":
            markdown_count += 1
            try:
                body = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError) as exc:
                errors.append(f"{relpath(path)} : lecture impossible ({exc})")
                continue
            for match in re.finditer(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", body):
                target = match.group(1).strip().split("#", 1)[0]
                if not target or target.startswith(("http://", "https://", "mailto:", "tel:")):
                    continue
                candidate = (path.parent / target).resolve()
                try:
                    candidate.relative_to(ROOT.resolve())
                except ValueError:
                    warnings.append(f"{relpath(path)} : lien sortant ignoré ({target})")
                    continue
                if not candidate.exists():
                    errors.append(f"{relpath(path)} : lien local introuvable ({target})")
    try:
        config = load_config()
    except BloboraError as exc:
        errors.append(str(exc))
        config = {"checks": []}
    print(f"Fichiers JSON analysés : {json_count}")
    print(f"Fichiers Markdown analysés : {markdown_count}")
    for error in errors:
        print(f"ERREUR: {error}", file=sys.stderr)
    for warning in warnings:
        print(f"AVERTISSEMENT: {warning}", file=sys.stderr)
    if errors:
        return 1
    print(f"Validation documentaire : OK ({len(warnings)} avertissement(s), {len(config.get('checks', []))} contrôle(s) configuré(s))")
    return 0

def command_check(args: argparse.Namespace) -> int:
    checks = load_config().get("checks", [])
    if not checks:
        print("Aucun contrôle configuré dans .blobora.toml.")
        return 0
    if not args.execute:
        print("Mode simulation — aucune commande exécutée.")
        for check in checks:
            print(f"- {check['name']}: {json.dumps(check['command'], ensure_ascii=False)}")
        print("Ajouter --execute pour autoriser l'exécution.")
        return 0
    results, failed = [], False
    for check in checks:
        print(f"\n== {check['name']} ==")
        try:
            result = subprocess.run(check["command"], cwd=ROOT, capture_output=True, text=True,
                                    timeout=check.get("timeout_seconds", 120), check=False, shell=False)
            if result.stdout:
                print(result.stdout[-args.output_limit:])
            if result.stderr:
                print(result.stderr[-args.output_limit:], file=sys.stderr)
            record = {"name": check["name"], "command": check["command"], "returncode": result.returncode}
            failed |= result.returncode != 0
        except subprocess.TimeoutExpired:
            record = {"name": check["name"], "command": check["command"], "returncode": None, "timed_out": True}
            failed = True
        except OSError as exc:
            record = {"name": check["name"], "command": check["command"], "returncode": None, "error": str(exc)}
            failed = True
        results.append(record)
    report = {"generated_at": datetime.now(timezone.utc).isoformat(), "checks": results, "success": not failed}
    write_local("checks/latest.json", json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print("Résultat global : " + ("SUCCÈS" if not failed else "ÉCHEC"))
    return 1 if failed else 0

def command_hub(args: argparse.Namespace) -> int:
    # Lazy import keeps T1/T2 usable without the optional MkDocs dependency.
    from hub import build_public, run_hub, validate_hub
    if args.hub_action == "validate":
        errors = validate_hub(ROOT)
        for error in errors:
            print(f"ERREUR: {error}", file=sys.stderr)
        if errors:
            return 1
        print("Project Hub : liens, images et frontières public/interne OK")
        return 0
    if args.hub_action == "build-public":
        errors = validate_hub(ROOT)
        if errors:
            for error in errors:
                print(f"ERREUR: {error}", file=sys.stderr)
            return 1
        return build_public(ROOT)
    return run_hub(ROOT)


def command_project(args: argparse.Namespace) -> int:
    from profiles import main as profiles_main
    argv = ["init"]
    if args.name is not None:
        argv.extend(["--name", args.name])
    if args.description is not None:
        argv.extend(["--description", args.description])
    if args.profiles is not None:
        argv.extend(["--profiles", args.profiles])
    if args.force:
        argv.append("--force")
    return profiles_main(argv)


def command_profile(args: argparse.Namespace) -> int:
    from profiles import main as profiles_main
    argv = ["list"] if args.profile_action == "list" else ["show", args.profile_name]
    return profiles_main(argv)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="blobora", description="Outils locaux communs aux projets Blobora.")
    parser.add_argument("--version", action="version", version="Blobora CLI 0.1.0")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("status", help="Afficher l'environnement et la configuration.")
    p.set_defaults(func=command_status)
    p = sub.add_parser("inventory", help="Inventorier les fichiers du dépôt.")
    p.add_argument("paths", nargs="*")
    p.add_argument("--output", help="Écrire le JSON sous .local/.")
    p.set_defaults(func=command_inventory)
    p = sub.add_parser("context", help="Construire un paquet de contexte textuel.")
    p.add_argument("paths", nargs="*", help="Fichiers ou dossiers à inclure explicitement.")
    p.add_argument("--changed", action="store_true", help="Sélectionner les fichiers modifiés/non suivis via Git.")
    p.add_argument("--max-file-bytes", type=int, default=100_000)
    p.add_argument("--max-total-bytes", type=int, default=500_000)
    p.add_argument("--output", help="Écrire le paquet sous .local/.")
    p.set_defaults(func=command_context)
    p = sub.add_parser("project", help="Initialiser la configuration d'un projet depuis le template.")
    project_actions = p.add_subparsers(dest="project_action", required=True)
    init = project_actions.add_parser("init", help="Créer les métadonnées et le profil actif du projet.")
    init.add_argument("--name", help="Nom du projet.")
    init.add_argument("--description", default="", help="Description courte.")
    init.add_argument("--profiles", help="Profils séparés par des virgules (vide = aucun).")
    init.add_argument("--force", action="store_true", help="Remplacer uniquement les deux fichiers générés.")
    init.set_defaults(func=command_project)
    p = sub.add_parser("profile", help="Consulter le catalogue des profils spécialisés.")
    profile_actions = p.add_subparsers(dest="profile_action", required=True)
    profile_actions.add_parser("list", help="Lister les profils disponibles.")
    show = profile_actions.add_parser("show", help="Afficher un profil.")
    show.add_argument("profile_name")
    p.set_defaults(func=command_profile)
    p = sub.add_parser("hub", help="Lancer, valider ou générer le Project Hub.")
    hub_actions = p.add_subparsers(dest="hub_action")
    hub_actions.add_parser("serve", help="Prévisualisation locale interactive.")
    hub_actions.add_parser("validate", help="Vérifier liens, images et séparation public/interne.")
    hub_actions.add_parser("build-public", help="Générer le site statique publiable.")
    p.set_defaults(func=command_hub, hub_action="serve")
    p = sub.add_parser("validate", help="Vérifier JSON et liens Markdown locaux.")
    p.set_defaults(func=command_validate)
    p = sub.add_parser("check", help="Lister ou exécuter les contrôles déclarés.")
    p.add_argument("--execute", action="store_true", help="Autoriser les commandes de .blobora.toml.")
    p.add_argument("--output-limit", type=int, default=12_000)
    p.set_defaults(func=command_check)
    return parser

def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if getattr(args, "command", None) == "context" and bool(args.changed) == bool(args.paths):
        parser.error("context exige soit des chemins, soit --changed (pas les deux).")
    if getattr(args, "max_file_bytes", 1) < 1 or getattr(args, "max_total_bytes", 1) < 1:
        parser.error("Les budgets de contexte doivent être positifs.")
    if getattr(args, "output_limit", 1) < 1:
        parser.error("--output-limit doit être positif.")
    try:
        return args.func(args)
    except BloboraError as exc:
        print(f"ERREUR: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
