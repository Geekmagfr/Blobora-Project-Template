# Project Hub — Documentation locale et vitrine

## Objectif

Chaque projet dispose d'un mini-site documentaire vivant, utilisable localement et publiable comme site vitrine. Le Project Hub rend le projet compréhensible à une personne qui ne connaît ni son code ni son historique.

Il ne nécessite pas de base de données. Les sources sont des fichiers texte et des ressources versionnés ; le site livré est statique.

## Publics et espaces

1. **Vitrine publique** : objectif, problème traité, public cible, fonctionnalités, interface, captures, démonstrations, état du projet, téléchargements et actualités.
2. **Documentation utilisateur** : prise en main, guide d'utilisation, FAQ, limites et dépannage.
3. **Installation et exploitation** : prérequis, installation, déploiement, configuration, sauvegardes, restauration, supervision, maintenance et mises à jour.
4. **Documentation développeur** : architecture, décisions, API, environnements, tests, contribution et conventions.
5. **Journal du projet** : évolutions, jalons, décisions et notes de version.

Ces espaces peuvent partager les mêmes sources, mais leur publication doit être contrôlée. Secrets, données privées, vulnérabilités non corrigées, notes internes et procédures sensibles ne sont jamais publiés par défaut.

## Sources et génération

- Sources principales : Markdown et métadonnées simples (YAML ou JSON selon le générateur).
- Ressources : images, captures, diagrammes, vidéos et exemples.
- Génération : HTML/CSS/JavaScript statiques via un générateur éprouvé choisi au jalon d'implémentation.
- Pas de base de données ni de CMS requis.
- Le générateur doit pouvoir être remplacé sans réécrire les contenus.
- Les contenus sont versionnés ; les sorties compilées et caches sont ignorés par Git sauf besoin documenté.

Ne pas développer un moteur Markdown complet si un outil maintenu répond au besoin.

## Lanceur local attendu

Une commande simple depuis la racine du dépôt démarre le site documentaire.

```text
BLOBORA PROJECT HUB

Documentation disponible :
http://127.0.0.1:PORT

1. Ouvrir dans le navigateur
2. Quitter

Votre choix :
```

Comportements :
- afficher l'adresse réellement utilisée ;
- écouter sur `127.0.0.1` uniquement par défaut ;
- choisir un port libre si le port préféré est occupé ;
- proposer l'ouverture dans le navigateur par défaut ;
- permettre de copier ou saisir l'adresse manuellement si l'ouverture automatique échoue ;
- arrêter proprement le serveur à la sortie ou avec Ctrl+C ;
- ne pas nécessiter Docker, base de données, Apache ou Nginx pour le mode local.

Un petit lanceur Python utilisant autant que possible la bibliothèque standard est une option privilégiée, à confirmer au jalon d'implémentation. Le lanceur reste indépendant du générateur de site.

## Structure indicative

```text
docs/
  public/
    presentation/
    features/
    interface/
    screenshots/
    news/
  user/
    getting-started/
    usage/
    faq/
  operations/
    installation/
    deployment/
    configuration/
    backup/
    maintenance/
    troubleshooting/
  development/
    architecture/
    api/
    testing/
    contribution/
  changelog/
```

La structure exacte peut être adaptée au projet. Ne pas créer des dossiers vides inutiles.

## Publication

Le même site statique doit pouvoir être publié sur GitHub Pages, un hébergement statique ou un serveur web classique. Publication facultative après revue : vérifier pages et liens, exclure contenus internes, contrôler droits des médias, maturité et exactitude des instructions d'installation.

## Mise à jour continue

La documentation est mise à jour dans la même tâche que le changement produit. Une fonctionnalité doit être marquée : prévue, en cours, expérimentale, disponible, dépréciée ou retirée.

Une évolution significative alimente le journal de développement et, si pertinent, la vitrine publique.

## Contrôles automatiques attendus

Liens internes et externes (selon mode réseau autorisé), images manquantes, pages absentes, métadonnées invalides, contenus internes inclus par erreur dans le build public, cohérence des versions documentées et rubriques obligatoires selon le profil.

Ces contrôles seront ajoutés progressivement ; cette spécification ne signifie pas qu'ils sont déjà implémentés.
