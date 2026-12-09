# CI-04.5 — Contrat de preuve compacte (proposition v1)

Ce rapport dynamique complète le [catalogue CI-03](CI-VALIDATION-CONTRACT.md) sans modifier son schéma v1. Le catalogue décrit les attentes ; la preuve décrit un constat daté. Local Manager possède déjà `tools/github_actions_evidence.py` et ses tests : le faire évoluer plutôt que créer un deuxième collecteur. Périmètre : lecture seule, GitHub en premier, Forgejo ultérieurement après essai. Aucun nouveau service, dépendance runtime ou mécanisme d'exécution de données.

## Modèle proposé

- [Schéma de rapport](../schemas/ci-evidence.schema.json), version indépendante du catalogue ; [exemple fictif, non probant](../examples/ci-evidence.example.json).
- Un rapport par dépôt et SHA demandé (HEAD local), horodaté UTC. Un résultat par identifiant de contrôle du catalogue ; aucune commande ni log dans le JSON.
- Pour chaque preuve : fournisseur, fichier workflow, run, tentative, identifiant exact du job, événement, SHA de tête rapporté par l'API, SHA effectivement testé (ou null), fondement de la vérification, durée d'exécution du job en secondes (ou null). Les durées ne représentent ni le temps de file ni des minutes facturées. Temps de file et métriques agrégées feront l'objet d'une extension après vérification des données disponibles.
- Le lien de diagnostic est reconstruit uniquement depuis le dépôt GitHub validé et les identifiants numériques du run/job, jamais depuis une URL arbitraire reçue. Aucune chaîne de log, nom de branche, titre ou message d'erreur brut dans le rapport. Diagnostics par codes fermés ; les journaux détaillés restent chez le fournisseur, consultés séparément si nécessaire.
- Le schéma contrôle la forme. Le consommateur doit en plus vérifier l'unicité des check_id, la correspondance avec le catalogue, les codes statut/raison (table ci-dessous), et l'égalité tested_sha == requested_sha pour toute preuve positive. Ne jamais assimiler une validation de la fusion synthétique d'une PR à une validation du commit de tête. Le champ head_sha de l'API est un indice, pas une preuve suffisante du checkout réellement testé. verified_checkout n'est autorisé qu'avec preuve liée au job et à sa tentative (par exemple attestation structurée du checkout vérifiée par le collecteur ; la présence d'un texte dans un log non fiable ne suffit pas). Sans mécanisme fiable, unknown / sha_unverified. Un workflow peut tester plusieurs checkouts ; ne pas prétendre prouver le SHA d'un contrôle si le lien n'est pas établi.

| Etat | Codes de raison acceptés |
|---|---|
| passed | job_success |
| failed | job_failure |
| skipped | job_skipped |
| pending | run_pending |
| cancelled | run_cancelled, job_cancelled |
| unknown | ambiguous, sha_unverified, invalid_response |
| not_collected | no_run, no_job, api_unavailable |
| manual_required | manual_check |
| not_applicable | outside_scope |

Un skip est un constat du fournisseur, pas la preuve que l'omission était justifiée ; seule une condition vérifiée (ou un contrôle agrégé qui la vérifie) répond à cette question. Les états failed/skipped/cancelled observés pour un SHA non vérifié ne doivent pas être attribués au SHA demandé : indiquer unknown et sha_unverified, sauf absence de preuve ou état pending clairement identifié. Un run annulé ou incomplet, une tentative non identifiable, une réponse tronquée, des jobs homonymes ambigus ou un résultat absent ne peuvent pas produire passed. Un résultat ancien ne supplante pas une tentative plus récente non concluante.

## Pilote Local Manager

1. Vérifier les routes API officielles et la provenance du SHA et de la tentative ; utiliser une collecte bornée, en lecture seule, sans redirection inter-hôte avec jeton. Garder les sorties actuelles compatibles tant que le nouveau rapport n'est pas adopté.
2. Ajouter un mode JSON opt-in, sans texte libre issu de l'API, avec tests déterministes (HTTP simulé) : absence de run/job, pagination incomplète, échec, annulation, pending, skip, doublon, neutral, rerun, mismatch SHA, checkout non attesté, champs inattendus et fuite de données. Le code de sortie de collecte ne constitue pas un verdict de fusion.
3. Vérifier contre les données GitHub d'un dépôt pilote ; distinguer statut collecté et preuve exacte. Les contrôles manuels restent non automatisés. Pas de transmission automatique à une IA.
4. Rapport compact humain : nombre de contrôles par état et liens construits pour anomalies ; ne pas masquer les inconnues. Mesurer taille du rapport avant/après, aucune conversion arbitraire en tokens.

Les tests du schéma et des exemples ne prouvent pas la collecte réelle. Cette PR est une proposition versionnée, pas l'adoption du format par Local Manager ni une garantie de compatibilité Forgejo.

## État du pilote

Le collecteur opt-in a été intégré dans [Local Manager PR 27](https://github.com/Geekmagfr/Blobora-Local-Manager/pull/27). Les tests locaux et le rejeu de métadonnées GitHub ont été rapportés ; la matrice macOS n'était pas confirmée au relevé. Le mode JSON ne produit pas encore de preuve positive de checkout. La [proposition ADR-0001](adr/0001-ci-checkout-evidence.md) définit les conditions de confiance et le laboratoire avant toute extension des états attestés. Le rapport humain et les mesures de taille restent à réaliser.
