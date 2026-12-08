# T9 — Détection des secrets et évaluation de Zensical

## Détection des secrets : Betterleaks

### Choix

Le template utilise **Betterleaks 1.10.1**, projet Go sous licence MIT, maintenu par l'équipe à l'origine de Gitleaks. La branche v1 est maintenue pour les correctifs ; la branche principale porte le développement de Betterleaks v2. Le choix de v1.10.1 est volontaire : utiliser une version stable publiée plutôt que basculer le template sur une branche de développement.

- Dépôt : https://github.com/betterleaks/betterleaks
- Licence : MIT
- Version utilisée : v1.10.1
- Archive Linux x86_64 : https://github.com/betterleaks/betterleaks/releases/download/v1.10.1/betterleaks_1.10.1_linux_x64.tar.gz
- SHA-256 vérifié avant exécution : `c174b42d7aa60caf58c0c3e555c0e4bed01fe6b0d99a412bce777b5af4ce913e`
- Guide d'analyse Git : https://github.com/betterleaks/betterleaks/blob/v1.x/docs/scanning.md#git

### Contrôle CI

Le workflow `.github/workflows/t9-secret-scan-zensical.yml` :
- se déclenche sur chaque PR, push, chaque semaine et manuellement ;
- récupère tout l'historique Git (`fetch-depth: 0`) ;
- télécharge une version exacte de Betterleaks et vérifie le SHA-256 de l'archive avant extraction ;
- analyse l'historique du dépôt et ses références locales avec `betterleaks git .` ;
- conserve le code de sortie non nul par défaut lorsqu'une fuite est trouvée ;
- masque les secrets dans la sortie (`--redact=100`) ;
- limite le jeton du workflow à `contents: read`, désactive la persistance des identifiants Git et ne transmet aucun jeton applicatif au scanner.

La validation de credentials et l'analyse d'identité/permissions sont explicitement désactivées. Le scanner détecte localement les motifs de secrets sans tenter de se connecter aux fournisseurs pour tester leur validité. Cela limite les effets de bord et évite d'envoyer les valeurs détectées à des API de validation.

### Première validation CI

Sur le commit de la PR #27, le workflow a produit les résultats suivants :
- Betterleaks v1.10.1 a parcouru 144 commits et environ 464,65 Ko de données Git en 468 ms ; résultat : `no leaks found`.
- Les deux builds de référence MkDocs ont réussi en mode strict.
- Les deux builds Zensical 0.1.5 ont réussi en mode strict.
- Le Hub local présente 11 pages HTML et le Hub public 7 pages HTML ; les deux ensembles de chemins sont identiques entre MkDocs et Zensical.
- OSV-Scanner a analysé les deux manifestes Python (5 paquets déclarés au total) et retourné `No issues found`, code 0.

Ces résultats valident l'intégration CI et la parité structurelle initiale. Ils ne constituent pas une revue visuelle ni une validation humaine de la recherche, des ancres, du rendu mobile, de l'accessibilité ou de tous les comportements interactifs.

### Limites et réponse à incident

- Un scanner ne garantit jamais l'absence de secrets : les formats inconnus, secrets chiffrés, transformations inhabituelles et règles non couvertes peuvent échapper à la détection.
- Les faux positifs doivent être examinés. Une exception doit être étroite, justifiée, commentée et revue ; ne jamais désactiver globalement une règle pour faire passer la CI.
- Si un vrai secret est détecté, le considérer comme compromis : le révoquer ou le faire tourner immédiatement, puis examiner l'historique et les copies éventuelles. Supprimer le secret du dernier fichier ne suffit pas.
- La sortie est redacted par défaut, mais les journaux de CI restent des données opérationnelles à accès contrôlé.
- La vérification du SHA-256 protège contre une archive différente de celle attendue ; elle ne remplace pas une vérification de signature ou d'attestation de provenance. Cette dernière reste à évaluer.

### Alternatives étudiées

- **Gitleaks** — scanner mature, licence MIT pour le moteur. Son Action GitHub officielle est soumise à une licence distincte (EULA commerciale) depuis v2 ; elle n'est pas retenue comme dépendance du template. Le moteur seul reste une alternative possible, mais le projet annonce une maintenance centrée sur les correctifs de sécurité et le développement de Betterleaks.
  - https://github.com/gitleaks/gitleaks
  - https://github.com/gitleaks/gitleaks-action
- **TruffleHog OSS** — large catalogue de détecteurs et vérification active possible, mais le projet est sous AGPL-3.0 depuis v3 et son mode de validation peut contacter les API fournisseurs. Non retenu pour ce premier contrôle CI sans besoin démontré de ces capacités.
  - https://github.com/trufflesecurity/trufflehog

## Évaluation de Zensical

### Choix de méthode

Zensical est le successeur développé par les créateurs de Material for MkDocs. Il peut lire les fichiers `mkdocs.yml` existants ; le projet peut donc tester le nouvel outil sans migrer sa configuration ni changer son processus de production.

La version d'évaluation est épinglée à `zensical==0.1.5` dans `requirements-hub-zensical-eval.txt`. Elle reste une version bêta : ce workflow est un banc d'essai et ne remplace pas le générateur actuel.

### Comparaison CI

Le job `zensical-evaluation` :
1. crée un environnement virtuel MkDocs isolé et construit le Hub local en mode strict ;
2. construit le site public avec la même configuration et les mêmes dépendances ;
3. crée un second environnement virtuel, indépendant, pour Zensical ;
4. reconstruit les deux sites avec les mêmes fichiers `mkdocs.yml` et `mkdocs.public.yml`, en mode strict ;
5. compare les chemins de toutes les pages HTML générées entre les deux moteurs, séparément pour le Hub local et le Hub public.

L'égalité des chemins HTML est un premier critère structurel, pas une preuve d'équivalence visuelle ou fonctionnelle. Une revue ultérieure devra comparer les pages représentatives, le rendu, la navigation, la recherche, les liens, les ancres, les images et les comportements spécifiques au thème.

### Décision

Aucune migration automatique n'est autorisée par cette évaluation. Material for MkDocs reste le générateur utilisé par défaut tant que :
- les builds Zensical ne sont pas strictement réussis ;
- la couverture des pages et des liens n'est pas vérifiée ;
- le rendu et les interactions du site public et du site local n'ont pas fait l'objet d'une revue humaine ;
- les écarts et fonctions non supportées ne sont pas documentés.

L'échéance amont annoncée pour Material for MkDocs est le 5 mai 2027. Une décision de migration devra être prise avant cette date, sur preuves et avec un retour arrière possible.

Sources :
- https://zensical.org/docs/compatibility/mkdocs/migration/
- https://zensical.org/docs/usage/build/
- https://zensical.org/docs/compatibility/mkdocs/plugins/
- https://pypi.org/project/zensical/
