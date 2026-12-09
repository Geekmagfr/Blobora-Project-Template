# Veille — CI/CD transversale Blobora (2026-12-09)

Provenance : échange mainteneur / agent ; pistes proposées, pas de décision d'intégration. Voir [audit CI-04](../../CI-TRANSVERSAL-AUDIT.md).

| Projet / ressource | Apport | Qualification initiale |
|---|---|---|
| [actionlint](https://github.com/rhysd/actionlint) | Analyse sémantique des workflows Actions, expressions, dépendances de jobs, intégration ShellCheck | MIT indiqué par le dépôt ; candidat prioritaire pour compléter Ruby YAML. Vérifier version, binaire et provenance avant adoption. |
| [Forgejo Actions : sécurité](https://forgejo.org/docs/v15.0/user/actions/security/) | Runner isolé et limites des runners hôte | Documentation officielle consultée ; candidat déjà retenu pour le laboratoire, pas validé sur le Mac. |
| [ShellCheck](https://github.com/koalaman/shellcheck) | Analyse scripts shell | A étudier avec actionlint, particulièrement Local Manager. |
| [OSV-Scanner](https://github.com/google/osv-scanner) | Vulnérabilités | Déjà présent dans T9 ; privilégier l'existant. |
| [Betterleaks](https://github.com/betterleaks/betterleaks) | Recherche de secrets | Déjà présent dans T9 ; ne pas doublonner avec Gitleaks sans comparaison. |
| [Gitleaks](https://github.com/gitleaks/gitleaks), [Trivy](https://github.com/aquasecurity/trivy), [Syft](https://github.com/anchore/syft) | Secrets, scans d'images, SBOM | Pistes à comparer dans T9 ; pas de déploiement concurrent automatique. |
| [PHPStan](https://github.com/phpstan/phpstan), [PHP-CS-Fixer](https://github.com/PHP-CS-Fixer/PHP-CS-Fixer), [PHPUnit](https://github.com/sebastianbergmann/phpunit) | Analyse, style, tests | Déjà utilisés par Portal. |
| [Rector](https://github.com/rectorphp/rector), [Infection](https://github.com/infection/infection) | Dépréciations, mutation | Pistes de maintenance et tests approfondis ; coût à mesurer. |
| [Playwright](https://github.com/microsoft/playwright), [axe-core](https://github.com/dequelabs/axe-core), [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci) | UI, accessibilité, performances | Pistes selon besoins de Portal ; pas de test matériel implicite. |
| [Renovate](https://github.com/renovatebot/renovate) | Mises à jour de dépendances multi-forges | A comparer avec Dependabot déjà en place, après pilote Forgejo. |
| [Semgrep](https://github.com/semgrep/semgrep), [OpenTelemetry](https://github.com/open-telemetry) | Sécurité code, observabilité | Pistes, vérifier frontière entre fonctionnalités libres et offres commerciales ; éviter infrastructure disproportionnée. |

Les fiches détaillées (licence au commit retenu, maintenance, provenance, sécurité, dépendances et comparaison) seront produites avant chaque adoption. Les pistes écartées ou différées resteront ici ; aucun outil supplémentaire n'est installé par ce lot.
