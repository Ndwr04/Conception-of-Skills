# Générateur pédagogique — Claude Skill

## Contenu
- `SKILL.md` : instructions principales du skill.
- `references/` : guides pédagogiques, scientifiques et web.
- `scripts/validate_site.py` : contrôle statique simple d'un fichier HTML.
- `experiments/prompts/` : trois prompts reproductibles.
- `examples/` : trois mini-sites de démonstration autonomes.
- `RAPPORT_PROJET.md` : trame de rapport à compléter avec les résultats réels.

## Installation dans Claude
1. Conserver le dossier `generateur-pedagogique` (après extraction de l'archive).
2. Dans Claude, ouvrir la gestion des Skills ou des capacités personnalisées (l'intitulé exact peut varier selon l'interface et l'offre).
3. Créer/importer un skill à partir du dossier ou de l'archive ZIP, selon les possibilités proposées.
4. Vérifier que `SKILL.md` est bien à la racine du skill.
5. Activer le skill.
6. Tester avec l'un des prompts de `experiments/prompts/`.

Si l'interface ne propose pas l'import d'une archive, créer le skill manuellement et copier le contenu de `SKILL.md`. Ajouter ensuite les fichiers de référence disponibles si l'interface le permet.

## Utilisation
Exemple :
« Crée un site pédagogique sur les listes chaînées, niveau débutant/intermédiaire, en C. Je veux une visualisation de l'insertion et de la suppression, deux exemples commentés, cinq exercices corrigés et les fichiers HTML/CSS/JS. »

Le skill doit demander une précision uniquement si elle est indispensable. Sinon, il annonce ses hypothèses.

## Langages
Le skill prend en charge plusieurs langages. Il choisit le langage en fonction de la notion si l'utilisateur ne précise rien. Il sépare toujours les exemples de chaque langage.

## Vérification locale
Python 3 est nécessaire uniquement pour utiliser le script de validation :
```bash
python scripts/validate_site.py examples/recursivite/index.html
python scripts/validate_site.py examples/listes-chainees/index.html
python scripts/validate_site.py examples/arbres-binaires/index.html
```
Ce script effectue des contrôles statiques simples. Il ne remplace ni un navigateur, ni un compilateur C/C++/Java, ni des tests fonctionnels.

## Limites
Les trois sites fournis sont des démonstrateurs initiaux du projet, pas une preuve que le skill Claude a été exécuté. Pour le rapport, exécuter les prompts dans Claude, conserver les sorties, noter les anomalies et remplir les tableaux d'évaluation. Ne pas inventer de résultats.
