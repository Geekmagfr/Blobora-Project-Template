#!/usr/bin/env python3
"""Blobora T1: local research registry and provenance inventory. Python 3.11+, stdlib only."""
from __future__ import annotations
import argparse, json, re, sys
from datetime import date
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "docs" / "research"
PROJECTS = RESEARCH / "projects"
THIRD_PARTY = RESEARCH / "third-party-components.json"
IGNORE_DIRS = {".git", ".local", ".cache", ".venv", "venv", "node_modules", "vendor", "dist", "build", "__pycache__"}
MANIFEST_NAMES = {"package.json","package-lock.json","npm-shrinkwrap.json","pnpm-lock.yaml","yarn.lock","pyproject.toml","requirements.txt","Pipfile","Pipfile.lock","Cargo.toml","Cargo.lock","go.mod","go.sum","composer.json","composer.lock","pom.xml","build.gradle","build.gradle.kts","Gemfile","Gemfile.lock"}
LICENSE_NAMES = {"LICENSE","LICENCE","COPYING","NOTICE","COPYRIGHT"}
REQUIRED_RECORD_FIELDS = {"id","name","url","category","consulted_on","version_examined","license_declared","license_verified","decision","status","notes_file"}
REQUIRED_COMPONENT_FIELDS = {"id","name","version","source_url","license","spdx","verification_status","decision","reviewed_on"}

def load_json(path: Path) -> Any:
    try: return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc: raise ValueError(f"{path.relative_to(ROOT)}: {exc}") from exc

def is_http_url(value: Any) -> bool:
    return isinstance(value, str) and value.startswith(("https://","http://"))

def validate_research():
    errors, records = [], []
    if not PROJECTS.exists(): return [f"Dossier absent : {PROJECTS.relative_to(ROOT)}"], records
    for path in sorted(PROJECTS.rglob("project.json")):
        try: item = load_json(path)
        except ValueError as exc: errors.append(str(exc)); continue
        missing = sorted(REQUIRED_RECORD_FIELDS - item.keys())
        if missing: errors.append(f"{path.relative_to(ROOT)} : champs absents : {', '.join(missing)}"); continue
        if not is_http_url(item["url"]): errors.append(f"{path.relative_to(ROOT)} : url doit être HTTP(S)")
        try: date.fromisoformat(item["consulted_on"])
        except (TypeError, ValueError): errors.append(f"{path.relative_to(ROOT)} : consulted_on doit être AAAA-MM-JJ")
        if item["license_verified"] not in {"yes","no","partial","unknown"}: errors.append(f"{path.relative_to(ROOT)} : license_verified invalide")
        if item["decision"] not in {"reuse","depend","adapt","inspire","develop","reject","study"}: errors.append(f"{path.relative_to(ROOT)} : decision invalide")
        if not (ROOT / item["notes_file"]).is_file(): errors.append(f"{path.relative_to(ROOT)} : notes_file introuvable : {item['notes_file']}")
        records.append(item)
    ids = [r.get("id") for r in records]
    if len(ids) != len(set(ids)): errors.append("Registre de recherche : identifiants id dupliqués")
    return errors, records

def validate_components():
    errors = []
    if not THIRD_PARTY.exists(): return [f"Registre absent : {THIRD_PARTY.relative_to(ROOT)}"], []
    try: data = load_json(THIRD_PARTY)
    except ValueError as exc: return [str(exc)], []
    if not isinstance(data, list): return ["third-party-components.json doit contenir une liste JSON"], []
    ids = []
    for index, item in enumerate(data):
        prefix = f"third-party-components.json[{index}]"
        if not isinstance(item, dict): errors.append(f"{prefix} doit être un objet"); continue
        missing = sorted(REQUIRED_COMPONENT_FIELDS - item.keys())
        if missing: errors.append(f"{prefix} : champs absents : {', '.join(missing)}"); continue
        ids.append(item["id"])
        if not is_http_url(item["source_url"]): errors.append(f"{prefix} : source_url doit être HTTP(S)")
        if item["verification_status"] not in {"verified","partial","unknown","blocked"}: errors.append(f"{prefix} : verification_status invalide")
        if item["decision"] not in {"approved","pending","rejected","removed"}: errors.append(f"{prefix} : decision invalide")
        try: date.fromisoformat(item["reviewed_on"])
        except (TypeError, ValueError): errors.append(f"{prefix} : reviewed_on doit être AAAA-MM-JJ")
    if len(ids) != len(set(ids)): errors.append("Registre tiers : identifiants id dupliqués")
    return errors, data

def render_index(records):
    lines = ["# Index des projets étudiés","","Index généré depuis les métadonnées JSON. Les fiches Markdown restent la référence qualitative.","","| Projet | Catégorie | Licence déclarée | Vérification | Décision | Consultation |","|---|---|---|---|---|---|"]
    for item in sorted(records, key=lambda x: x["name"].casefold()):
        lines.append(f"| [{item['name']}]({item['notes_file']}) | {item['category']} | {item['license_declared']} | {item['license_verified']} | {item['decision']} | {item['consulted_on']} |")
    return "\n".join(lines) + "\n"

def dependency_inventory():
    manifests, licenses, spdx = [], [], []
    for path in ROOT.rglob("*"):
        if not path.is_file() or any(part in IGNORE_DIRS for part in path.parts): continue
        rel = path.relative_to(ROOT).as_posix()
        if path.name in MANIFEST_NAMES: manifests.append({"path": rel, "kind": path.name})
        if path.name.upper() in LICENSE_NAMES: licenses.append(rel)
        try:
            if path.stat().st_size > 1_000_000: continue
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError): continue
        hits = re.findall(r"SPDX-License-Identifier:\s*([^\r\n*]+)", content)
        if hits: spdx.append({"path": rel, "identifiers": sorted(set(x.strip() for x in hits))})
    return {"schema_version":1,"scope":"repository","generated_by":"scripts/t1.py inventory",
            "dependency_manifests":sorted(manifests,key=lambda x:x["path"]),
            "license_files":sorted(licenses),"spdx_file_declarations":sorted(spdx,key=lambda x:x["path"]),
            "limitations":["Manifest inventory only; this is not a resolved dependency graph or complete SBOM.",
            "Transitive dependencies and resolved versions require ecosystem-native lockfile tooling.",
            "SPDX declarations and license texts are evidence to review, not a legal compatibility decision."]}

def main():
    parser = argparse.ArgumentParser(description="Blobora T1 research and provenance helpers")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    index = sub.add_parser("index-research"); index.add_argument("--write",action="store_true")
    inventory = sub.add_parser("inventory"); inventory.add_argument("--write",action="store_true"); inventory.add_argument("--json",action="store_true")
    args = parser.parse_args()
    if args.command == "validate":
        errors, records = validate_research(); component_errors, components = validate_components(); errors.extend(component_errors)
        print(f"Fiches de recherche : {len(records)}"); print(f"Composants tiers enregistrés : {len(components)}")
        for error in errors: print(f"ERREUR: {error}",file=sys.stderr)
        if errors: return 1
        print("Validation des registres : OK"); return 0
    if args.command == "index-research":
        errors, records = validate_research()
        for error in errors: print(f"ERREUR: {error}",file=sys.stderr)
        if errors: return 1
        output = render_index(records)
        if args.write:
            target = RESEARCH / "INDEX.md"; target.write_text(output,encoding="utf-8"); print(f"Index écrit : {target.relative_to(ROOT)}")
        else: print(output,end="")
        return 0
    if args.command == "inventory":
        report = dependency_inventory()
        if args.write:
            target = ROOT / ".local" / "dependency-inventory.json"; target.parent.mkdir(parents=True,exist_ok=True)
            target.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8"); print(f"Inventaire écrit : {target.relative_to(ROOT)}")
        elif args.json: print(json.dumps(report,indent=2,ensure_ascii=False))
        else:
            print(f"Manifestes repérés : {len(report['dependency_manifests'])}")
            print(f"Fichiers de licence repérés : {len(report['license_files'])}")
            print(f"Fichiers avec déclaration SPDX : {len(report['spdx_file_declarations'])}")
            print("Note : inventaire indicatif, pas une SBOM complète.")
        return 0
    return 2

if __name__ == "__main__": raise SystemExit(main())
