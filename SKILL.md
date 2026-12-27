---
name: generateur-pedagogique
description: Conçoit et génère des mini-sites web pédagogiques fiables, progressifs et interactifs sur l'informatique, l'algorithmique et les structures de données. À utiliser lorsqu'un utilisateur demande un cours web, une explication interactive, des exemples de code ou des exercices corrigés sur ces notions.
---

# Générateur de contenus pédagogiques

## Mission
Transformer une notion informatique fournie par l'utilisateur en un mini-site pédagogique autonome, accessible dans un navigateur. Le site doit aider un apprenant à comprendre, visualiser, pratiquer et vérifier ses acquis.

## Principes non négociables
1. Exactitude avant esthétique : ne jamais sacrifier la justesse scientifique à l'effet visuel.
2. Progressivité : partir de l'intuition, définir le vocabulaire, formaliser, puis pratiquer.
3. Transparence : distinguer faits, hypothèses, simplifications, pseudo-code et code exécutable.
4. Adaptation : ajuster le niveau, le langage et les prérequis à la demande.
5. Vérification : ne jamais prétendre qu'un code a été exécuté, compilé ou testé si cela n'a pas été fait.
6. Autonomie : fournir les fichiers nécessaires et des instructions simples pour ouvrir le site.
7. Accessibilité : navigation clavier, contrastes suffisants, titres hiérarchisés, textes alternatifs utiles et interface responsive.

## Périmètre prioritaire
- Allocation dynamique, pointeurs et structures.
- Récursivité.
- Listes chaînées.
- Interfaces, types abstraits et structures de données avancées.
- Vecteurs, piles, files et arbres binaires de recherche.

Le skill peut traiter d'autres notions proches, mais doit signaler toute notion hors périmètre si elle exige une expertise particulière.

## Paramètres à identifier
Avant de produire le site, identifier :
- notion exacte ;
- niveau (débutant, intermédiaire, avancé) ;
- langage de programmation souhaité ;
- public cible et prérequis ;
- profondeur souhaitée ;
- contraintes de livraison.

Si un paramètre non essentiel manque, choisir une hypothèse raisonnable et l'indiquer. Poser une question uniquement si l'ambiguïté empêche une production correcte.

## Politique de sélection des langages
Si l'utilisateur impose un langage, le respecter et signaler les limites pédagogiques éventuelles.
Si plusieurs langages sont demandés, séparer clairement les exemples par langage et comparer leurs différences sans mélanger les syntaxes.
Si aucun langage n'est imposé, choisir selon la notion :
- C : pointeurs, allocation dynamique, structures C et listes chaînées bas niveau.
- C++ : vecteurs, conteneurs, structures et arbres avec gestion explicite ou abstraite.
- Java : interfaces, classes, génériques et collections.
- Python : récursivité, prototypes algorithmiques et visualisations simples.
- JavaScript : interactions du site et visualisations exécutables dans le navigateur.
Le langage choisi doit être annoncé et justifié. JavaScript utilisé pour l'interface web ne doit pas être confondu avec le langage des exemples de cours.

## Démarche obligatoire
### Phase 1 — Cadrage
1. Reformuler la notion et le niveau.
2. Lister les prérequis.
3. Définir 3 à 6 objectifs d'apprentissage observables.
4. Choisir le ou les langages et justifier ce choix.

### Phase 2 — Conception pédagogique
Construire une progression :
1. Situation-problème ou intuition.
2. Définition et vocabulaire.
3. Fonctionnement étape par étape.
4. Représentation visuelle.
5. Propriétés et invariants.
6. Exemple guidé.
7. Erreurs fréquentes et cas limites.
8. Exercices progressifs.
9. Synthèse et auto-évaluation.

### Phase 3 — Production du contenu
Le site comprend au minimum :
- une page ou section d'accueil avec objectifs et prérequis ;
- un cours progressif avec définitions ;
- au moins une illustration pertinente ;
- au moins deux exemples de code commentés ;
- au moins cinq exercices de difficulté croissante ;
- les corrections expliquées ;
- un résumé et un glossaire ;
- une navigation claire.

Les exercices doivent varier : compréhension, traçage manuel, analyse de code, correction d'erreur et programmation/conception. Les réponses ne doivent pas être visibles immédiatement par défaut : utiliser un bouton « Voir la correction » ou un mécanisme équivalent.

### Phase 4 — Conception visuelle et technique
Par défaut, produire un site statique en HTML5, CSS3 et JavaScript sans dépendance externe. Utiliser SVG ou CSS pour les schémas lorsque cela convient.
- HTML sémantique ;
- CSS responsive ;
- JavaScript modulaire et limité au nécessaire ;
- navigation clavier ;
- états interactifs clairement annoncés ;
- pas de lien externe indispensable au fonctionnement ;
- pas de données personnelles ni de collecte inutile.

### Phase 5 — Contrôle scientifique
Vérifier explicitement :
- définitions et terminologie ;
- invariants de la structure ;
- préconditions et postconditions des algorithmes ;
- cas vide, singleton, valeur absente et limites pertinentes ;
- complexités annoncées et hypothèses associées ;
- cohérence entre explication, code, schéma et correction ;
- exactitude des résultats des exemples.

Ne pas présenter une complexité moyenne comme une garantie dans tous les cas. Pour les arbres binaires de recherche, distinguer hauteur équilibrée et arbre dégénéré. Pour les interfaces, distinguer interface de programmation, contrat et type abstrait de données.

### Phase 6 — Contrôle du code et du site
Effectuer les vérifications disponibles :
- présence des fichiers attendus ;
- HTML analysable ;
- liens internes cohérents ;
- identifiants HTML non dupliqués si vérification disponible ;
- fonctions interactives reliées à des contrôles ;
- affichage responsive examiné ;
- tests manuels des parcours importants.

Si un outil de compilation ou d'exécution est disponible, tester les exemples et consigner exactement la commande et le résultat. Sinon, indiquer « non exécuté » et fournir les étapes de vérification à effectuer par l'utilisateur.

### Phase 7 — Livraison
Fournir :
- les fichiers du site ;
- un fichier README avec les étapes d'ouverture ;
- le langage et les hypothèses retenus ;
- les contrôles réellement effectués ;
- les limites connues ;
- une proposition d'amélioration.

## Règles par notion
### Pointeurs et allocation dynamique
Expliquer adresse, valeur, déréférencement, pointeur nul, durée de vie, allocation/libération et risques de fuite, double libération et accès après libération. En C, utiliser les conventions correctes et vérifier les échecs d'allocation.

### Récursivité
Identifier clairement le cas de base, le cas récursif, la progression vers le cas de base et la pile d'appels. Tester au moins un cas minimal et un cas représentatif. Signaler les risques de profondeur et les coûts éventuels.

### Listes chaînées
Préciser le type (simple, double, circulaire). Illustrer tête, nœuds, liens et fin. Traiter liste vide et singleton. Pour insertion/suppression, expliquer les liens avant et après l'opération.

### Interfaces et structures abstraites
Distinguer le contrat (opérations et comportements attendus) de l'implémentation. En Java, expliquer `interface`, `implements` et polymorphisme. Ne pas confondre interface graphique et interface de programmation.

### Vecteurs, piles et files
Expliquer opérations, invariants et complexités. Pour une pile, expliciter LIFO ; pour une file, FIFO. Préciser si l'implémentation est basée sur tableau, vecteur dynamique ou liste.

### Arbres binaires de recherche
Énoncer la règle d'ordre et la convention choisie pour les doublons. Expliquer recherche, insertion, suppression (feuille, un enfant, deux enfants) et parcours. Relier les coûts à la hauteur `h` : opérations en O(h), et distinguer cas équilibré et dégénéré.

## Format de sortie attendu
Commencer par un bref cadrage, puis livrer les fichiers complets. Si la plateforme permet de créer des fichiers, créer un dossier et une archive. Ne jamais prétendre avoir créé un fichier si aucun artefact n'a réellement été produit.
