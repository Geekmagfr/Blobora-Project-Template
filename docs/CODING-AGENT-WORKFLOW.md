# Mode opératoire ChatGPT, agents de code et CI — T12.1

Décision du mainteneur du 9 décembre 2026 : rendre prioritaire la transition vers une collaboration conversationnelle et des agents de code opérant dans les dépôts. Ce guide applique le [contrat de collaboration](COLLABORATION-CONTRACT.md) sans modifier les règles d'autorisation de [AGENTS.md](../AGENTS.md). Statut : pilote approuvé dans son principe, validation réelle à réaliser.

## Routage des missions

| Mission | Exécutant privilégié | Preuve |
|---|---|---|
| Idées, arbitrages, spécification et coordination | ChatGPT ou agent conversationnel | Ticket, spécification ou ADR proportionnée |
| Modification de code, tests et diagnostic matériel | Agent de code local (Codex Local pour le pilote) | Diff, commandes et résultats |
| Travail isolable sans matériel ni secrets locaux | Agent de code cloud, si disponible | Branche, PR et résultats de tests |
| Contrôles déterministes reproductibles | Outils locaux et CI | Résultat et SHA exact |
| Arbitrage à risque, approbation et fusion | Mainteneur | Décision explicite |

Ne pas imposer un fournisseur aux dépôts dérivés. Codex est un choix de pilote, pas une dépendance d'exécution ou de CI. Aucun transfert automatique de conversation, d'identifiants ou de droits entre agents n'est présumé.

## Passation par Git

Une mission complète remplace les confirmations intermédiaires de routine. Le coordinateur consigne objectif, référence et SHA de départ, périmètre, critères d'acceptation, contrôles et opérations exclues. L'agent vérifie le contexte actuel, lit AGENTS.md et le manifeste, inspecte l'état Git et travaille sur une branche dédiée. Il enchaîne les étapes autorisées, corrige les erreurs dans le périmètre et s'arrête pour une décision hors périmètre ou une action sensible.

La restitution contient : branche, SHA, fichiers, commandes réellement lancées, preuves, contrôles non exécutés, risques et prochaine décision éventuelle. Un seul ticket ou document de mission fait foi ; éviter de copier l'historique du chat. Le coordinateur relit les preuves et suit la CI ; une revue indépendante reste une tâche séparée si nécessaire. Aucune fusion ou publication sans validation requise.

## Sécurité du poste et coût

- Accès limité au dépôt ou worktree choisi ; ne pas autoriser tout le disque pour contourner un contrôle. Examiner les changements locaux avant toute écriture.
- Lecture seule pour la prise en main. Toute extension des droits doit être justifiée par une mission précise. Ne pas installer, arrêter des services, migrer, manipuler des données réelles ou écraser des fichiers sans accord explicite.
- Ne pas transmettre de secrets, chemins personnels, journaux bruts ou données privées à un agent distant ; expurger les preuves avant publication. Garder les sorties détaillées localement, hors Git.
- Préférer les contrôles rapides locaux et la CI existante pour les matrices. Ne pas dupliquer systématiquement les tests de tous les dépôts.
- Mesurer, quand disponible : interventions humaines nécessaires, temps écoulé, exécutions inutiles, coût/tokens et incidents. Ne pas inventer de métrique faute de mesure.

## Déploiement progressif

1. Local Manager : ouvrir le clone local dans le mode code ; vérifier instructions, état Git, droits effectifs sur le volume et exécuter des tests simulés sans moteur réel.
2. Effectuer un diagnostic Apple Container en lecture seule sur le matériel réel sans modifier les services ; distinguer mesures réelles et simulations. Une éventuelle correction constitue une mission distincte avec critères et contrôles.
3. Réaliser une petite PR via le flux conversation → mission Git → agent de code → CI → revue humaine. Vérifier la restitution des preuves.
4. Comparer les résultats au flux manuel précédent. Ne généraliser qu'après validation du pilote par le mainteneur.
5. Étendre à Portal, puis aux autres dépôts concernés ; coordonner la CI locale Forgejo avec CI-04. Les projets autonomes hors périmètre restent exclus.

Échec ou indisponibilité du mode local : rester en lecture seule, décrire le blocage, utiliser le cloud pour les travaux compatibles et ne pas assimiler ses résultats à des tests matériels.

## Références officielles (consultées le 9 décembre 2026)

- [Prise en main Codex](https://developers.openai.com/learn/developers-codex-plugin) : application de bureau et CLI.
- [Codex CLI](https://developers.openai.com/codex/cli).
- [Instructions AGENTS.md](https://developers.openai.com/codex/guides/agents-md).
- [Sécurité Codex](https://developers.openai.com/codex/security).

Les options et interfaces peuvent évoluer : vérifier la documentation actuelle avant installation ou changement de droits.
