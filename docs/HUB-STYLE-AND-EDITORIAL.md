# Identité visuelle et ligne éditoriale du Project Hub

## Principe

Le Project Hub fournit une architecture documentaire commune, pas une identité graphique ou une personnalité éditoriale imposée. Chaque projet dérivé choisit librement un rendu cohérent avec son domaine, son public et sa maturité.

Le socle technique commun garantit la structure, la séparation des audiences, la validation des liens, la prévisualisation locale et la construction du site public. Le thème et le contenu restent adaptables.

## Liberté graphique

Chaque projet peut adapter :
- palette, typographie, logo, iconographie et illustrations ;
- thème clair, sombre ou hybride ;
- composition des pages, navigation, cartes, schémas, animations et médias ;
- vocabulaire visuel et niveau de sophistication du rendu.

Les personnalisations ne doivent pas compromettre la lisibilité, le contraste, l'accessibilité, la navigation clavier, le responsive ni les performances. Les polices et ressources distantes ne doivent pas devenir des dépendances critiques : prévoir des polices de secours et un rendu acceptable hors ligne lorsque c'est pertinent.

La cohérence avec la thématique est recherchée, pas l'uniformité entre projets.

## Deux espaces, deux registres

### Documentation technique interne

Le ton est formel, précis, neutre et professionnel. Les consignes doivent être non ambiguës, les états clairement qualifiés et les hypothèses distinguées des faits. Éviter les plaisanteries, références culturelles ou formulations qui pourraient masquer une exigence.

### Vitrine publique

Le ton est libre et adapté au public visé. Le projet peut tutoyer ses visiteurs, employer un ton décontracté, faire preuve d'humour ou utiliser des références à la culture geek, populaire ou spécialisée.

Exemples possibles :
- un projet de slot racing peut adopter le tutoiement et le vocabulaire convivial de la communauté ;
- un outil destiné aux passionnés de technologie peut jouer avec des références de science-fiction ou de culture pop ;
- un produit professionnel peut préférer une présentation sobre et institutionnelle.

Aucune de ces tonalités n'est obligatoire. Le choix appartient au projet et peut évoluer avec son public.

## Exigences communes à tous les contenus

La liberté de ton ne dispense jamais de :
- présenter fidèlement l'état réel du projet ;
- distinguer disponible, expérimental, en cours, prévu et abandonné ;
- ne pas transformer une intention en fonctionnalité annoncée ;
- respecter les droits sur les images, marques, citations et références ;
- éviter les données personnelles, secrets et informations internes dans la vitrine ;
- maintenir une information compréhensible et accessible.

L'humour et les références culturelles ne doivent pas rendre les informations importantes incompréhensibles.

## Mise en œuvre

- Les pages de `hub/public/` définissent la vitrine et sa personnalité.
- Les pages de `hub/internal/` restent formelles.
- Les styles et médias du site sont versionnés dans le dépôt.
- La prévisualisation locale permet de vérifier ensemble les espaces public et interne.
- Le build public ne doit contenir que `hub/public/`.

Le mainteneur valide le rendu et le contenu avant toute publication.
