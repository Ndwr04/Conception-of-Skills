# Référentiel d'exactitude scientifique

## Contrôle commun
- Définir précisément les termes.
- Donner les hypothèses avant les complexités.
- Vérifier les exemples à la main ou par exécution.
- Aligner le schéma avec l'état réel décrit par le code.
- Traiter les cas limites.
- Signaler les conventions retenues.

## Complexité
Toujours préciser la mesure considérée (temps ou mémoire), la taille d'entrée et les hypothèses. Utiliser O(h) pour les opérations d'un ABR non équilibré, avec h la hauteur ; h peut être logarithmique si l'arbre est équilibré et linéaire s'il est dégénéré.

## C et mémoire
Distinguer pointeur et objet pointé. Ne pas déréférencer un pointeur nul ou invalide. Chaque allocation réussie doit avoir une stratégie de libération. Éviter les accès après `free`, les doubles `free` et les fuites.

## Récursivité
Un appel récursif doit progresser vers un cas de base. Décrire le coût de la pile. Ne pas présenter Fibonacci récursif naïf comme efficace : son temps est exponentiel, sauf mémoïsation ou autre optimisation.

## Interfaces et TAD
Un type abstrait de données spécifie un ensemble d'opérations et leur comportement ; une interface de langage peut exprimer un contrat. Une interface n'est pas à elle seule une implémentation.
