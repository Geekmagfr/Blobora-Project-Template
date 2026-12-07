# Dossier d'ingénierie

Ce dossier accueille les documents propres au projet produits à partir des modèles. Les modèles génériques restent dans `templates/` et ne doivent pas être remplis directement.

## Organisation conseillée

```text
docs/
  engineering/
    README.md
    needs/
    requirements/
    specifications/
    decisions/
    plans/
    test-strategies/
    reviews/
```

Créer uniquement les sous-dossiers réellement utilisés. Les artefacts peuvent être regroupés par fonctionnalité si cela rend les liens plus clairs.

## Convention de nommage

- `NEED-001-nom-court.md`
- `REQ-001-nom-court.md`
- `SPEC-001-nom-court.md`
- `ADR-001-nom-court.md`
- `PLAN-001-nom-court.md`
- `TEST-STRATEGY-001-nom-court.md`
- `REVIEW-001-nom-court.md`

Les identifiants sont stables et uniques à l'échelle du dépôt. Ne pas renommer un identifiant pour refléter un changement de titre.

## États documentaires

Employer un état explicite : `Proposé`, `En revue`, `Approuvé`, `En cours`, `Vérifié`, `Accepté`, `Remplacé` ou `Retiré`. Pour une ADR, utiliser aussi les états propres décrits dans le modèle ADR.

## Démarrer

1. Copier le modèle adapté depuis `templates/` vers le dossier du projet.
2. Remplacer toutes les instructions entre crochets.
3. Relier les artefacts par leurs identifiants.
4. Mettre à jour les liens lorsque les documents sont déplacés.
5. Conserver les décisions et changements de statut dans Git.

La formalisation est proportionnée au risque : ne pas créer sept documents pour une petite correction.
