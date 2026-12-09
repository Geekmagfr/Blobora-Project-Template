# Gouvernance de la mémoire des idées et des connaissances

## Objectif

La mémoire du projet ne se limite ni à une liste de tâches ni à un backlog de fonctionnalités. Elle conserve les idées utiles, les découvertes, les pistes écartées et les enseignements afin qu'ils restent retrouvables et puissent servir à d'autres projets.

Elle doit permettre de répondre à trois questions :
- Qu'avons-nous imaginé ou identifié comme piste intéressante ?
- Qu'avons-nous découvert dans l'écosystème open source, y compris sans l'adopter ?
- Pourquoi avons-nous retenu, différé ou écarté une solution ?

## Trois catégories complémentaires

### 1. Idées et besoins

Conserver les propositions de fonctionnalités, améliorations, expérimentations, usages, besoins transversaux et suggestions issues des échanges avec les mainteneurs ou les agents.

Une idée peut être :
- à explorer ou à préciser ;
- en étude ou en expérimentation ;
- retenue et planifiée ;
- en cours de réalisation ;
- réalisée et convertie en fonctionnalité, exigence ou jalon ;
- différée, écartée ou conservée comme inspiration.

Une idée n'est pas automatiquement une tâche, une promesse, une décision d'architecture ou un engagement de livraison.

### 2. Veille et ressources open source

Conserver les projets, bibliothèques, frameworks, outils, démonstrateurs, jeux de données et ressources qui apportent une connaissance utile, qu'ils soient retenus ou non.

Les fiches détaillées des projets étudiés restent dans `docs/research/projects/`, selon [la politique de recherche et de réutilisation](RESEARCH-AND-REUSE.md). Le registre d'idées peut pointer vers ces fiches ; il ne doit pas recopier leur analyse technique ou juridique.

Une ressource peut être conservée pour :
- une réutilisation directe ou comme dépendance ;
- un fork ou une adaptation éventuelle ;
- une inspiration à réimplémenter indépendamment ;
- une référence technique ou pédagogique ;
- la compréhension d'une approche écartée.

### 3. Décisions et enseignements

Conserver les raisons des choix, les alternatives évaluées, les contraintes découvertes et les leçons qui pourraient éviter de refaire la même analyse.

Les décisions structurantes approuvées restent dans les ADR et les spécifications. Les fiches de recherche restent la référence pour les analyses de projets tiers. Le registre d'idées conserve un résumé et des liens, pas une seconde copie de ces documents.

## Provenance et attribution

Toute entrée doit distinguer clairement son origine :
- proposition du mainteneur ou d'un contributeur ;
- proposition d'un agent IA ;
- idée co-construite au cours d'un échange ;
- fonctionnalité ou approche observée dans un projet tiers ;
- enseignement issu d'un test ou d'une expérimentation.

Lorsque la source est externe, conserver le nom du projet, son URL officielle et, si possible, la version ou le commit étudié. Ne jamais présenter comme originale une fonctionnalité déjà observée ailleurs. L'inspiration n'autorise pas la copie de code, de documentation, d'assets ou d'éléments protégés.

## Règles de tenue du registre

- Conserver les idées durables, réutilisables ou ayant influencé une décision ; ne pas archiver chaque pensée fugace.
- Préserver le sens de la proposition initiale et distinguer celle-ci des compléments ou reformulations.
- Donner un identifiant stable à chaque entrée et ne pas le réutiliser.
- Indiquer une origine, une date d'ajout, un état et les liens utiles.
- Garder visibles les idées différées ou écartées lorsqu'elles portent un enseignement ; expliquer brièvement pourquoi.
- Lorsqu'une idée devient un besoin, une exigence, une tâche, un jalon ou une fonctionnalité, conserver le lien vers l'artefact résultant et marquer l'idée comme convertie, sans effacer son historique.
- Relier les entrées aux fiches de recherche, ADR, spécifications, issues et PR plutôt que dupliquer leur contenu.
- Réexaminer les entrées à l'occasion d'une évolution pertinente ; ne pas imposer une revue périodique coûteuse à tous les projets.
- Ne pas confondre priorité, maturité, décision et statut d'implémentation.

## Organisation conseillée

Chaque dépôt peut maintenir un fichier racine `IDEAS.md` ou `IDEES.md`, selon la langue et les conventions déjà utilisées. Le nom existant d'un registre doit être conservé pour éviter les doublons.

Le fichier sert d'index lisible et durable. Les fiches de recherche, ADR, spécifications et plans détaillés restent dans leurs emplacements respectifs. Un projet peut créer des fichiers séparés si son registre devient volumineux, à condition de conserver un index clair.

Le modèle [IDEAS-REGISTER-TEMPLATE.md](IDEAS-REGISTER-TEMPLATE.md) peut être copié et adapté. Les identifiants sont locaux au dépôt, par exemple `IDEA-001` ou `ID-001`.

## Confidentialité et publication

Le registre peut être public si son contenu est destiné à l'être. Ne jamais y placer de secrets, données personnelles, informations de sécurité exploitables ou détails opérationnels internes. Séparer les notes internes des éléments de vitrine publique lorsque nécessaire.

## Rôle des agents IA

Les agents doivent signaler les idées et ressources pertinentes rencontrées pendant leur travail, proposer leur archivage et, dans le périmètre autorisé, mettre à jour le registre et ses liens. Ils doivent préserver la provenance et ne pas transformer seuls une proposition en décision approuvée ou en engagement de réalisation.

Un agent peut enrichir une idée avec des pistes et des risques, mais doit distinguer explicitement les ajouts de la proposition d'origine. Les décisions importantes restent soumises à la gouvernance et aux validations du mainteneur.

## Capitaliser les incidents techniques et les essais matériels

Exemple de référence : [retour d'expérience Blobora Portal — Apple Container, exFAT et réseau, 09/12/2026](https://github.com/Geekmagfr/Blobora-Portal/blob/41027c41f5c9984d365b259e33da7431c7914e56/docs/development/troubleshooting/apple-container-exfat-virtiofs.md). Les échecs de réouverture de fichiers malgré des métadonnées valides et le changement d'IP d'une base après redémarrage ont conduit à distinguer preuve, hypothèse, contournement et correction pérenne.

Pour chaque incident significatif, archiver une fiche de dépannage dans le dépôt responsable, reliée à la documentation d'exploitation et aux jalons concernés. Éviter la duplication : les autres projets référencent la source et traduisent les enseignements en exigences propres à leur périmètre.

Structure recommandée :

1. Date, versions exactes, architecture, moteur, système de fichiers, mode de montage, contexte, profil et commit ; distinguer les informations inconnues.
2. Symptômes exacts, impact, résultat attendu et réel ; reproducteur minimal et isolé, sans action destructive ni donnée réelle.
3. Hypothèses testées, résultats positifs et négatifs, contrôles différentiels, références aux essais numérotés.
4. Cause établie ou hypothèse explicitement qualifiée ; ne pas généraliser à d'autres versions ou environnements sans preuve.
5. Contournement réellement vérifié, conditions d'application, limites, risques, retour arrière et préservation des données.
6. Correction proposée, propriétaire, critères de régression, validations encore manquantes, état du suivi et lien vers PR/jalon.

Principes réutilisables :

- Mesurer la fonctionnalité réelle (lecture du contenu et non seule existence du fichier ; requête SQL/HTTP et non seul état running). Tester le cycle de vie, les changements d'identité/adresse et la persistance.
- Séparer code, dépendances reconstructibles et données persistantes lorsque pertinent. Tester sauvegarde et restauration, droits et confidentialité ; ne jamais masquer un état existant par un volume vide sans migration contrôlée.
- Automatiser les scénarios reproductibles en CI quand possible, mais distinguer résultats simulés et essais sur matériel réel. Indiquer clairement non testé, échec, réussite et réussite partielle.
- Pour une campagne interactive, numéroter les essais, identifier visuellement leur début, journaliser stdout/stderr et le code retour réel, avec un fichier distinct horodaté (exemple : `test-001-2026-12-09_14-17-04.log`). Ne pas faire dépendre la réussite du seul code retour de tee.
- Conserver les journaux bruts localement avec accès limité et politique de rétention ; publier uniquement des extraits nécessaires expurgés des secrets, données personnelles, cookies et chemins d'hôte. Ne jamais déposer une configuration réelle ou un dump brut dans un dépôt public.
- Transformer les enseignements en tests, critères d'acceptation et documentation, sans confondre une proposition de correction avec sa livraison. La fiche de retour d'expérience ne remplace ni ADR ni décision d'architecture lorsque celle-ci est requise.
