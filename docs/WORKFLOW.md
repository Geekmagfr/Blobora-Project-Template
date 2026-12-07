# Workflow de développement

Le cycle standard est décrit ci-dessous. Pour les artefacts, identifiants, traçabilité et niveaux de formalisation, voir [le workflow d'ingénierie](ENGINEERING-WORKFLOW.md).

## Cycle standard

1. **Comprendre** : besoin, utilisateurs, contraintes, contexte du dépôt.
2. **Explorer** : recherche de l'existant et archivage des candidats pertinents (T1).
3. **Spécifier** : exigences, cas d'usage, critères d'acceptation.
4. **Concevoir** : architecture, modularité, paramètres, interfaces, ADR.
5. **Planifier** : tâches petites, dépendances et fichiers concernés.
6. **Implémenter** : changements ciblés et progressifs.
7. **Vérifier** : tests, build, lint, sécurité, documentation (outils locaux T2).
8. **Revoir** : risques, régression, qualité, licences et cohérence.
9. **Livrer** : PR, résumé, résultats et limites.
10. **Valider** : décision humaine, fusion et publication.

## Proportionnalité

Adapter les documents à l'impact, au risque et à la réversibilité. Une correction isolée n'exige pas un dossier complet ; une évolution architecturale, de sécurité, de données ou de conception physique à risque demande une traçabilité plus poussée. Ne jamais produire des documents vides uniquement pour cocher une case.

## Définition de terminé

Une tâche n'est terminée que lorsque critères d'acceptation satisfaits, tests pertinents exécutés (ou absence expliquée), documents à jour, dépendances/licences évaluées, effets de bord signalés et diff relu.

## Pull Requests

Une PR contient contexte et objectif, périmètre et choix, alternatives si choix structurant, fichiers affectés, tests et résultats, captures pour changements visibles, risques et actions différées. Relier les IDs de besoin/exigences/tâches/tests lorsqu'ils existent.

La fusion reste une décision du mainteneur.
