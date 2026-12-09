# Veille — Attestation du checkout CI (2026-12-09)

Provenance : chantier CI-04.5, étude de solutions libres avant choix d'architecture. Aucun composant ajouté ou installé dans ce lot. Les versions, commits et SBOM seront contrôlés avant l'essai.

| Composant | Licence / rôle | Appréciation et limite |
|---|---|---|
| [GitHub CLI](https://github.com/cli/cli) ([licence MIT](https://github.com/cli/cli/blob/trunk/LICENSE)) | Vérificateur maintenu, contraintes de politique par flags | Candidat pour le laboratoire GitHub, indépendance du runtime Python conservée. Version exacte et structure de sortie à tester. |
| [actions/attest](https://github.com/actions/attest) | Action open source produisant des attestations signées via Sigstore ; licence au commit retenu à contrôler | Candidat ; support du prédicat personnalisé et des permissions spécifiques documentés. Vérifier actualité, licence, commit, dépendances et portée des permissions avant usage. |
| [Sigstore / Fulcio](https://github.com/sigstore/fulcio) | CA OIDC, certificats courts ; politique de licence Apache-2.0 de Sigstore | Composant de confiance existant, pas de déploiement privé. Les attributs GitHub sont mappés dans le fichier de configuration public ; la preuve réelle doit confirmer le mapping. |
| [Cosign](https://github.com/sigstore/cosign) ([licence Apache-2.0](https://github.com/sigstore/cosign/blob/main/LICENSE)) | Signature et vérification portables | Alternative pour Forgejo ; différée, pas de doublon avec gh pendant l'essai. |
| [in-toto attestations](https://github.com/in-toto/attestation), [attestation-verifier](https://github.com/in-toto/attestation-verifier) ([licence Apache-2.0](https://github.com/in-toto/attestation-verifier/blob/main/LICENSE)) | Format d'assertions et piste de vérification générique | Réutiliser le format existant ; vérifier maturité et maintenance du vérificateur avant toute adoption, pas de fork. |

## Sources vérifiées

- [GitHub — déclencheurs et SHA de pull request](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows) : le checkout par défaut peut porter sur le commit de fusion.
- [GitHub — attestations d'artefacts](https://docs.github.com/en/actions/concepts/security/artifact-attestations) : signature via Sigstore, distinction infrastructure publique et privée. Signature à vérifier, pas une preuve universelle du contenu.
- [GitHub — attestations et workflows réutilisables](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/increase-security-rating) : identité du workflow signataire et isolation utiles ; les garanties de provenance d'un build ne prouvent pas automatiquement un contrôle de tests.
- [Manuel gh attestation verify](https://cli.github.com/manual/gh_attestation_verify) : contraintes de dépôt, workflow/digest signataire, digest source, type de prédicat, refus des runners auto-hébergés, sortie JSON, limites de collecte. Tester la version employée et la présence des attributs nécessaires.
- [Config identité Fulcio](https://github.com/sigstore/fulcio/blob/main/config/identity/config.yaml) : le modèle GitHub construit l'URI d'invocation avec le run et la tentative ; pas d'identifiant numérique de job dans cette URI. La configuration seule n'est pas une preuve du certificat réellement obtenu.
- [GitHub — sécurité pull_request_target](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target) : ne pas exécuter de code non fiable dans un contexte disposant de privilèges. 

Conclusion : proposer l'usage limité de composants existants, sans signature maison et sans changer les permissions des projets actifs. La liaison job exacte et l'isolation du contrôle restent à démontrer. Voir [ADR proposée](../../adr/0001-ci-checkout-evidence.md).
