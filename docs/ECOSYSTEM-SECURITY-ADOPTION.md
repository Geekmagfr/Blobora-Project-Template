# Audit préliminaire — adoption du socle qualité et sécurité Blobora

> État : inventaire documentaire et configuration partielle, réalisé le 8 décembre 2026. Ce document n'est ni un audit de sécurité exhaustif, ni une certification. Les fichiers non inspectés et les réglages administratifs GitHub restent à vérifier.

## 1. Objectif et méthode

Le socle du template (Dependabot, OSV-Scanner et Betterleaks) constitue une référence candidate, pas un paquet à copier mécaniquement. Chaque dépôt doit déclarer ses technologies, artefacts, surfaces d'attaque et validations pertinentes.

L'inventaire distingue :
- **constaté** : information lue dans un fichier du dépôt ou une configuration effectivement inspectée ;
- **à confirmer** : présence, activation ou couverture non vérifiée ;
- **manuel requis** : contrôle qui dépend d'un réglage GitHub, d'un environnement réel ou d'une décision humaine.

La présence d'une règle dans la documentation ne prouve pas qu'un workflow l'exécute. De même, un workflow existant ne prouve pas que les protections administratives du dépôt sont activées.

## 2. Inventaire des dépôts

| Dépôt | Position dans l'écosystème | Profil de risque / validations à privilégier | État observé |
|---|---|---|---|
| Blobora-Project-Template | Socle commun et modèle de nouveaux dépôts | Python/outillage documentaire, workflows, dépendances d'actions, secrets, SBOM des artefacts lorsqu'ils existent | T9 documenté : Dependabot, OSV-Scanner et PR Betterleaks/Zensical. La PR #27 reste soumise à revue et fusion humaine. |
| Blobora-Portal | Plateforme centrale et modules | PHP/Composer, sécurité web et identité, base de données, intégrations, archives publiées, provenance et signature des livraisons | CI applicative inspectée : permissions globales `contents: read`, qualification des changements, contrôles PHP/Composer, tests et recette Nextcloud. Workflow de publication distinct avec `contents: write`. Pas d'inspection exhaustive de tous les workflows ni des réglages administratifs. |
| Blobora-Automotive | Projet de l'écosystème, monorepo à composants distincts | Android/JVM, web/PWA, services, dépendances embarquées, simulateurs ; séparer tests logiciels et validations matérielles | Gouvernance IA et stratégie CI lues. Elles imposent une validation proportionnée, le moindre privilège et la distinction simulation/matériel. Workflows et gestionnaires de dépendances à inventorier. |
| Blobora-Slot-Racing | Projet spécialisé relié à Portal, domaines et actifs propres | Dépendances logicielles selon les sous-domaines, import de fichiers, provenance des modèles 3D, CAO, géométrie, catalogue et BOM | AGENTS.md et QUALITE_SECURITE.md lus. Exigences spécifiques de provenance et de validation numérique/physique documentées. Workflow réel et manifestes à inventorier. |
| Blobora-Local-Manager | Outil local d'administration de l'environnement Blobora | Bash/Python, entrées distantes non fiables, chemins, Git en lecture/avance rapide, collecte GitHub en lecture seule | README et AGENTS.md lus. Le gestionnaire refuse l'exécution des commandes déclarées par les projets ; sa CI réelle et ses manifestes de dépendances restent à confirmer. |
| Blobora-Gaming | Application statique autonome | HTML/CSS/JavaScript, ressources locales, dépendances minimales, confidentialité locale et tests navigateur ciblés | AGENTS.md et stratégie CI lus. Le profil documentaire recommande explicitement de ne pas ajouter de backend ou de framework sans besoin. Configuration réelle à inventorier. |
| Blocky-SR | Projet autonome distinct | Application Blockly/JavaScript, sandbox d'exécution, dépendances npm, intégration matériel éventuelle | README inspecté : projet MIT, Node.js, Blockly et js-interpreter annoncés. Hors périmètre de cette généralisation ; audit complet ultérieur. |
| test-cicd | Laboratoire CI/CD | Portabilité forge, runners isolés, permissions, cache, secrets et mesure des coûts | README inspecté : laboratoire de conception, Forgejo cible et GitHub miroir. Les éléments décrits comme cibles ne sont pas réputés déployés. Ne pas lui appliquer un socle de production avant qualification de ses expériences. |

## 3. Principes d'adoption par profil

### Socle commun minimal

À évaluer pour chaque dépôt de code actif :
- détection de secrets sur les commits et PR, avec règles d'exclusion étroites et sortie masquée ;
- permissions minimales et absence de secrets de production dans les validations de contributions ;
- surveillance des dépendances réellement déclarées et analyse de vulnérabilités adaptée aux formats présents ;
- suivi des mises à jour d'actions et de dépendances ;
- validation syntaxique des workflows modifiés ;
- règles de branche et protections administratives vérifiées séparément ;
- rapports de contrôle distinguant `passed`, `failed`, `skipped`, `not_applicable` et `manual_required`.

### Contrôles spécifiques

- **Portal** : conserver sa CI spécialisée. Compléter l'analyse des dépendances Composer, la détection de secrets et la sécurité des workflows sans dupliquer les tests PHP, les tests de base ou la recette Nextcloud. Relier une SBOM et les attestations aux archives réellement publiées ; ne pas les produire comme si elles décrivaient un artefact inexistant.
- **Automotive** : détecter les manifestes réellement utilisés par chaque composant (Gradle, npm, Python, conteneurs ou firmware selon présence). Distinguer les dépendances de développement, les bibliothèques embarquées et les blobs/SDK. Ne jamais présenter le simulateur comme validation d'un véhicule ou d'un périphérique.
- **Slot-Racing** : appliquer les contrôles logiciels aux manifestes présents ; compléter par inventaire de provenance/licences des modèles 3D, fichiers CAO, bibliothèques et données catalogue. Une SBOM logicielle seule ne couvre pas les actifs mécaniques et physiques.
- **Local-Manager** : contrôler Bash/Python et les manifestes ; tester les entrées malformées et les chemins ; vérifier que la collecte GitHub reste en lecture seule et liée au SHA exact. Ne jamais exécuter les scripts, commandes ou URL déclarés par les dépôts analysés.
- **Gaming** : conserver une CI légère, sans ajouter de backend, service externe ou dépendance de test lourde par principe. Contrôler syntaxe, liens/ressources locales, sécurité des dépendances si un manifeste existe, et comportements navigateur ciblés.
- **Blocky-SR** : hors périmètre actuel ; prévoir un audit dédié de la sandbox, des dépendances npm et des intégrations matérielles avant toute adoption.
- **test-cicd** : conserver son rôle de laboratoire. Toute expérience de runner, cache, forge ou action doit être étiquetée comme proposée, testée ou déployée avec preuve.

## 4. Éléments à vérifier avant toute généralisation

1. Inventorier pour chaque dépôt tous les workflows, déclencheurs, permissions, actions référencées et usages de secrets.
2. Inventorier les manifestes, lockfiles, dépendances embarquées, sous-modules, outils système et artefacts distribués.
3. Vérifier la présence et la couverture réelle de Dependabot, OSV ou d'un scanner équivalent, ainsi que du scan de secrets.
4. Vérifier les réglages GitHub : secret scanning, push protection, Dependabot alerts/security updates, règles de branche, approbations requises et restrictions de fusion. Ces réglages ne sont pas déduits des fichiers Git.
5. Pour Portal, vérifier le parcours de publication et la signature des archives/catalogues ; définir la SBOM au niveau de chaque artefact distribué.
6. Évaluer les besoins de provenance/attestation seulement lorsque les artefacts et la chaîne de publication sont identifiés.
7. Vérifier les workflows sur leur HEAD exact et rapporter les jobs ignorés séparément des jobs réussis.

## 5. Stratégie de déploiement recommandée

1. Stabiliser le socle du template après revue humaine de la PR #27.
2. Terminer l'inventaire technique et administratif de Portal, puis préparer une PR ciblée qui ajoute uniquement les contrôles manquants.
3. Auditer Automotive et Local Manager séparément, puis proposer leurs profils adaptés.
4. Auditer Slot-Racing sur ses actifs logiciels et non logiciels.
5. Conserver Gaming avec une CI légère ; ne pas le rendre dépendant de Blobora Portal.
6. Garder Blocky-SR et les autres projets explicitement autonomes hors de cette vague jusqu'à leur audit dédié.

Aucune modification de workflow ou de réglage administratif n'est autorisée implicitement par cet audit. Chaque adoption fera l'objet d'une PR ciblée, avec preuves CI et revue humaine.

## 6. Sources de l'inventaire

Les constats ci-dessus proviennent des fichiers suivants, consultés sur la branche par défaut le 8 décembre 2026 :
- Template : `AGENTS.md`, `docs/T9-SECURITY-BASELINE.md`, `docs/T9-SECRET-SCANNING.md`, `docs/ECOSYSTEM-AUDITS.md`.
- Portal : `README.md`, `SECURITY.md`, `docs/CI-VALIDATION.md`, `.github/workflows/ci.yml`, `.github/workflows/release.yml`, `composer.json`.
- Automotive : `README.md`, `AI_WORKFLOW.md`, `docs/CI-STRATEGY.md`.
- Slot-Racing : `README.md`, `AGENTS.md`, `docs/QUALITE_SECURITE.md`.
- Local Manager : `README.md`, `AGENTS.md`, `docs/CI-STRATEGY.md`.
- Gaming : `AGENTS.md`, `docs/CI-STRATEGY.md`.
- Blocky-SR : `README.md`.
- test-cicd : `README.md`.

Les chemins non listés ici n'ont pas été exhaustivement inspectés. L'absence d'une mention dans cet audit ne signifie donc pas l'absence d'un contrôle dans le dépôt.
