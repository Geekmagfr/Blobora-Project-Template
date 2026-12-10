# Audits de dépendances, licences et SBOM par écosystème

Ce guide complète [LICENSING.md](LICENSING.md). Il propose des points de départ, pas une certification juridique ou de sécurité. Les outils et commandes sont facultatifs : sélectionner ceux qui correspondent aux technologies réellement utilisées.

Pour l'état concret des dépôts de l'écosystème, les profils d'adoption et les contrôles restant à vérifier, voir [l'audit préliminaire d'adoption du socle qualité et sécurité](ECOSYSTEM-SECURITY-ADOPTION.md). Cet inventaire distingue les faits constatés des éléments à confirmer et ne remplace pas l'audit technique complet de chaque dépôt.

## Principes communs

1. Identifier les manifestes, lockfiles, sous-modules, dépendances embarquées et artefacts distribués.
2. Verrouiller les versions et conserver les sources de provenance.
3. Générer les rapports dans `.local/audits/` par défaut.
4. Distinguer dépendances directes, transitives, optionnelles, de développement et embarquées.
5. Conserver outil/version/date/périmètre et erreurs de couverture.
6. Examiner les licences et notices au niveau des fichiers, pas seulement du dépôt.
7. Comparer les résultats et signaler les éléments non identifiés ; ne pas convertir « inconnu » en « libre ».

## Matrice indicative

| Écosystème | Manifestes / lockfiles | Audit de dépendances et vulnérabilités | SBOM / provenance |
|---|---|---|---|
| Python | pyproject.toml, requirements*.txt, poetry.lock, uv.lock | pip-audit ; outil natif du gestionnaire | CycloneDX ou SPDX via outil compatible |
| JavaScript / TypeScript | package.json, package-lock.json, pnpm-lock.yaml, yarn.lock | npm audit ou audit du gestionnaire utilisé | CycloneDX / SPDX |
| Android / JVM | settings.gradle*, build.gradle*, gradle.lockfile, version catalogs | Gradle dependency insight ; scanner compatible Gradle | SBOM Gradle / CycloneDX |
| Rust | Cargo.toml, Cargo.lock | cargo audit | cargo cyclonedx ou équivalent |
| Go | go.mod, go.sum | govulncheck | CycloneDX / SPDX |
| .NET | *.csproj, packages.lock.json, Directory.Packages.props | dotnet list package --vulnerable (selon SDK) | CycloneDX / SPDX |
| Embarqué | platformio.ini, west.yml, CMake, manifests vendor | outils du gestionnaire/toolchain ; revue des composants intégrés | SBOM incluant bibliothèques et blobs firmware |
| Infrastructure | Dockerfile, compose, Helm, Terraform, lockfiles | Trivy ; scanners IaC appropriés | Syft ou équivalent sur images et sources |
| CAO / 3D | fichiers sources, BOM, fichiers d'assets, sous-modèles | provenance manuelle, vérification des notices et conditions | inventaire de composants et ressources, pas seulement SBOM logiciel |
| Électronique | BOM, références fabricant, fichiers CAO, firmware | vérification datasheets, obsolescence, restrictions et provenance | BOM versionnée + inventaire firmware/logiciels embarqués |

## Commandes illustratives

Exécuter uniquement les commandes pertinentes, après installation et lecture de leur documentation officielle.

```sh
# Python
python -m pip_audit

# Rust
cargo audit

# Go
govulncheck ./...

# Infrastructure / images et dépôts
trivy fs .
syft dir:. -o cyclonedx-json=.local/audits/sbom.cdx.json
```

Les syntaxes et options évoluent : vérifier les versions installées avant de figer ces commandes dans `.blobora.toml`. Ne pas ajouter automatiquement tous ces outils au template.

## Politique de décision

- Vulnérabilité : qualifier exploitabilité, exposition, correctif disponible et risque résiduel ; ne pas appliquer automatiquement une mise à niveau majeure.
- Licence inconnue : suspendre l'intégration ou la redistribution de l'élément concerné jusqu'à vérification.
- SBOM incomplète : documenter les composants non détectés, notamment code copié, firmware précompilé, blobs et assets.
- Résultat automatisé : preuve technique à examiner, jamais un avis juridique.
- Pour une livraison distribuée, conserver la SBOM et les notices exigées dans le format et l'emplacement attendus par l'écosystème.

## Prochaine étape d'un projet

Déclarer dans son profil les gestionnaires et outils réellement utilisés, leurs versions, les commandes de contrôle approuvées et les chemins de rapports. Les intégrer aux contrôles locaux seulement après revue ; l'exécution reste explicite avec `--execute`.
