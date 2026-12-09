# ADR-0001 — Preuve du checkout et identité du job CI

- **Date :** 2026-12-09
- **Statut :** proposée
- **Décideurs :** mainteneur Blobora (validation attendue) ; proposition de l'agent.

## Contexte

Le [rapport compact CI-04.5](../CI-EVIDENCE-CONTRACT.md) est désormais implémenté en mode opt-in dans Local Manager ([PR 27](https://github.com/Geekmagfr/Blobora-Local-Manager/pull/27)). Un résultat terminal sans preuve de checkout reste inconnu. Le SHA de tête exposé par GitHub ne suffit pas : sur pull_request, le checkout par défaut porte sur la fusion synthétique, pas nécessairement sur la tête de la PR. Une preuve doit relier le dépôt, le SHA réellement contrôlé, le contrôle, le job et sa tentative.

Classification : capacité transversale d'outillage des projets, pas fonctionnalité métier de Portal. Spécification et politique communes dans le Template ; expérimentation dans le dépôt existant test-cicd ; consommateur Local Manager après conclusion du pilote. Aucun nouveau dépôt, service, changement de schéma public ni dépendance runtime dans cette PR.

## Options étudiées

| Option | Avantage | Limite / décision proposée |
|---|---|---|
| Métadonnées GitHub, logs, résumé ou JSON non signé | Rapide, déjà accessible | Le contenu peut être fabriqué par le code exécuté ; ne suffit jamais à verified_checkout. |
| Vérifier un workflow approuvé et sa définition immuable, comparer les étapes via API | Peu de composants ; rattachement exact du job | Confiance conditionnelle dans la forge, le runner et la définition, sans signature indépendante du contenu. Piste de diagnostic, pas preuve positive retenue pour le pilote. |
| Attestation in-toto signée avec Sigstore, vérification par gh | Signature et identité du workflow, format existant, vérificateur libre | Ne garantit ni vérité de la déclaration ni identité numérique du job ; exige une politique et une expérimentation de liaison stricte. Candidat pour le laboratoire. |
| Cosign / vérificateur in-toto indépendant | Portabilité potentielle, utile pour Forgejo | Identité du runner et racine de confiance à définir ; ne pas exploiter de PKI privée avant besoin. Différé. |

Voir [veille détaillée](../research/reports/2026-12-09-ci-attestation.md).

## Décision proposée

Ne pas réinventer de cryptographie. Expérimenter d'abord un rapport minuscule signé avec `actions/attest` et vérifié par `gh attestation verify` dans test-cicd. Le rapport signé est un artefact distinct du rapport consommateur v1 ; son format de laboratoire n'est pas encore un contrat public.

**Frontière de confiance :** la source d'autorité est une politique approuvée hors du checkout candidat (dépôt et identifiant immuables, workflow signataire et digest autorisés, identité du workflow appelant, contrôle autorisé, événement, environnement de runner). Ni le catalogue du projet ni le rapport signé ne peuvent élargir cette politique. Une signature de workflow quelconque, même issue du bon dépôt, ne suffit pas.

### Périmètre du premier essai

- Dépôt public de laboratoire déjà existant, runner GitHub hébergé, déclenchement push sur main uniquement après revue, un seul job de preuve, sans matrice ni réutilisation d'artefacts de tentatives antérieures. Aucun changement dans les workflows des projets actifs.
- Checkout explicite du SHA d'événement ; action tierce figée au commit après vérification ; credentials Git non persistés. Vérification du HEAD par Git avant et après le contrôle. Le contrôle initial exécute exclusivement des commandes fixes approuvées (lecture de Git et comparaison de SHA) et aucun script du checkout.
- Si le SHA diverge, le contrôle échoue ; aucun rapport de réussite n'est signé. Le test négatif est un essai séparé du laboratoire : ne jamais introduire un échec artificiel dans les contrôles de production.
- Un seul job fixe est autorisé à émettre la preuve. Permissions strictement locales à ce job ; aucun secret durable, aucun jeton OIDC ou bundle dans les logs. Les permissions exigées par la version choisie de l'action devront être vérifiées et déclarées avant implémentation.
- Ne pas donner de capacité d'attestation à des tests exécutant du code de PR non fiable. Le passage à de vrais tests applicatifs nécessite un modèle d'isolation distinct, revue des canaux de communication et des risques de falsification (y compris fichiers, environnement, processus et cache). Ne pas prétendre qu'un job signataire séparé atteste à lui seul l'exécution effective du job de test.

### Conditions cumulatives de vérification

1. Obtenir l'artefact comme donnée non fiable ; limiter taille, nombre de bundles, durée et ressources. Aucune exécution de son contenu. Valider strictement la forme, clés uniques, types et valeurs (SHA complet, identifiants positifs, un contrôle, aucun secret).
2. Vérifier digest SHA-256 de l'artefact, signature, identité OIDC, racines et preuve temporelle avec un vérificateur maintenu ; politique de vérification fournie localement, jamais par les données reçues. Tester les contraintes de dépôt, workflow signataire, digest signataire et runner hébergé. Ne jamais accepter le seul code de sortie ni le prédicat non vérifié.
3. Vérifier les attributs signés de dépôt (y compris identifiant stable), source, workflow appelant et identité de l'invocation. La configuration publique Fulcio lie l'invocation GitHub au run et à la tentative, **pas au job numérique**. Vérifier en pratique que les attributs attendus sont accessibles dans le résultat/bundle validé ; aucune hypothèse sur le champ JSON ou son format.
4. Via API authentifiée de la forge, sélectionner la tentative exacte, vérifier la liste exhaustive des jobs et leur identité. Pour ce pilote : un seul job au total, unique et conforme au workflow approuvé, sans ambiguïté ; run et job terminés avec success ; concordance avec les identifiants du rapport. Si ces conditions ne permettent pas de lier le job de façon univoque, rester inconnu. Toute future généralisation multi-jobs nécessite un mécanisme de liaison supplémentaire, pas un rapprochement par nom seul.
5. Le SHA mesuré avant et après le contrôle doit être égal au SHA demandé et au SHA signé attendu pour ce pilote push. Vérifier le contrôle et son résultat dans la déclaration signée, et la conclusion API distinctement. Un SHA de fusion synthétique ne devient pas un SHA de tête. Pas de preuve positive après relance si seule l'ancienne tentative possède une attestation.
6. La preuve reste une assertion sous hypothèses de confiance explicites (GitHub, runner hébergé, code du workflow approuvé, vérificateur et racines). Elle ne prouve ni l'absence de vulnérabilité du code ni la sûreté d'un runner compromis.

### Critères d'acceptation du laboratoire

| Cas | Attendu |
|---|---|
| Push approuvé, checkout mesuré exact, contrôle exécuté, signature vérifiée, job unique et réussi | Candidat à verified_checkout après revue des preuves réelles |
| Artefact altéré, bundle invalide, signataire ou dépôt/digest non autorisé | Refus |
| Run / tentative divergents, ancienne tentative rejouée, job homonyme ou ambigu | Refus |
| SHA demandé différent, checkout de fusion, checkout modifié durant le contrôle | Refus |
| Job échoué, annulé, ignoré, en cours ou liste incomplète | Jamais passed |
| Attribut signé absent, vérificateur absent, API indisponible, attestation expirée ou invérifiable | Jamais passed |
| Déclaration non signée, champ attestant lui-même son statut, secret ou données inattendues | Refus |

Les tests négatifs simulent des entrées au vérificateur lorsque le scénario n'est pas reproductible sans risque. Distinguer preuves réelles et fixtures. Mesurer temps supplémentaire, taille de l'artefact et appels réseau ; aucune estimation arbitraire de tokens ni coût garanti.

## Conséquences

- Le rapport v1 Local Manager reste inchangé et conserve unknown / sha_unverified jusqu'à démonstration de chaque condition du pilote et décision de revue.
- Aucune attribution de passed aux PR ni aux tests applicatifs dans cette étape. La couverture des forks, des runners locaux Forgejo et des matrices est explicitement différée.
- La politique de confiance doit être mise à jour par revue lors des changements de workflow ou d'outil ; pas d'acceptation automatique d'un digest inconnu.
- Pas de contrôle bloquant nouveau, de workflow actif supplémentaire, de publication d'attestation ni de permission élargie dans la présente PR.

## Références

- [Contrat de preuve compacte](../CI-EVIDENCE-CONTRACT.md)
- [Veille et composants](../research/reports/2026-12-09-ci-attestation.md)
- [Laboratoire test-cicd](https://github.com/Geekmagfr/test-cicd)
