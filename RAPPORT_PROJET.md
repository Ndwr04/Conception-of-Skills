# Rapport de projet — Conception d'un skill de génération de contenus pédagogiques

> **Important :** compléter les champs entre crochets après avoir exécuté le skill dans Claude. Les résultats, notes, captures et observations doivent provenir des expérimentations réelles.

## 1. Introduction
Ce projet vise à concevoir un skill capable de transformer une notion d'informatique ou d'algorithmique en un site web pédagogique interactif. Les notions ciblées sont l'allocation dynamique, les pointeurs, les structures, la récursivité, les listes chaînées, les interfaces, les vecteurs, les piles, les files et les arbres binaires de recherche.

La problématique est la suivante : comment formaliser une méthode réutilisable permettant à une IA de produire des ressources pédagogiques à la fois progressives, exactes, interactives et techniquement vérifiables ?

## 2. Présentation des skills, fonctionnement et outils
Un skill est un ensemble organisé d'instructions et de ressources qui guide un assistant dans une tâche spécialisée. Dans ce projet, `SKILL.md` décrit la mission, les paramètres, les étapes de production, les règles scientifiques, les exigences web et les contrôles.

Outils et technologies prévus :
- Claude Skills : chargement et activation de la compétence ;
- HTML5 : structure ;
- CSS3 : présentation responsive ;
- JavaScript : interactions ;
- SVG/CSS : schémas ;
- Python : contrôle statique complémentaire.

Le skill ne remplace pas un compilateur ou un navigateur de test. Les contrôles doivent être distingués selon qu'ils sont réellement exécutés ou seulement recommandés.

## 3. Démarche de conception et justification des choix
La conception suit une démarche modulaire :
1. cadrage de la demande ;
2. choix du langage ;
3. conception pédagogique ;
4. génération du contenu ;
5. génération du site ;
6. vérification scientifique et technique ;
7. livraison documentée.

Le choix d'un skill généraliste spécialisé dans un domaine cohérent permet de réutiliser une structure pédagogique commune tout en adaptant les règles aux particularités de chaque notion. La prise en charge de plusieurs langages est gérée par une politique explicite de sélection et de séparation des exemples.

## 4. Contenu intégral du skill et instructions d'utilisation
Insérer ici le contenu intégral de `SKILL.md` ou le joindre en annexe. Le dossier contient également les référentiels pédagogiques, scientifiques et web.

Installation : importer le dossier comme skill dans l'interface Claude qui prend en charge les Skills, vérifier que `SKILL.md` est à la racine, activer la compétence puis lancer un prompt expérimental. Si l'import de dossier n'est pas disponible, créer le skill manuellement et copier les instructions principales.

## 5. Demandes adressées à l'IA et réalisations correspondantes
### Test 1 — Récursivité
Prompt : reprendre `experiments/prompts/01-recursivite.txt`.
Réalisation : [nom du dossier/fichier généré].
Capture : [insérer une capture].
Observations : [à compléter après exécution].

### Test 2 — Listes chaînées
Prompt : reprendre `experiments/prompts/02-listes-chainees.txt`.
Réalisation : [nom du dossier/fichier généré].
Capture : [insérer une capture].
Observations : [à compléter après exécution].

### Test 3 — Arbres binaires de recherche
Prompt : reprendre `experiments/prompts/03-arbres-binaires.txt`.
Réalisation : [nom du dossier/fichier généré].
Capture : [insérer une capture].
Observations : [à compléter après exécution].

## 6. Analyse comparative
Noter chaque production sur 100 selon la grille ci-dessous. Justifier chaque note par un élément observé et conserver les preuves (captures, code, résultats de tests).

| Critère | Pondération | Récursivité | Listes chaînées | ABR |
|---|---:|---:|---:|---:|
| Exactitude scientifique | 25 | À mesurer | À mesurer | À mesurer |
| Qualité pédagogique | 20 | À mesurer | À mesurer | À mesurer |
| Illustrations | 15 | À mesurer | À mesurer | À mesurer |
| Qualité du code | 15 | À mesurer | À mesurer | À mesurer |
| Exercices/corrections | 10 | À mesurer | À mesurer | À mesurer |
| Ergonomie | 10 | À mesurer | À mesurer | À mesurer |
| Robustesse technique | 5 | À mesurer | À mesurer | À mesurer |
| **Total** | **100** | **À mesurer** | **À mesurer** | **À mesurer** |

## 7. Analyse critique
À compléter à partir des résultats observés :
- réussites : [exemples concrets] ;
- erreurs scientifiques ou algorithmiques : [exemples et corrections] ;
- limites pédagogiques : [exemples] ;
- problèmes d'ergonomie ou d'accessibilité : [exemples] ;
- problèmes de code et tests : [résultats] ;
- améliorations apportées entre les versions : [différences précises].

Ne pas attribuer à Claude une erreur qui n'a pas été observée et ne pas présenter une hypothèse comme un résultat expérimental.

## 8. Conclusion
La conclusion devra revenir sur l'atteinte des objectifs, la capacité de généralisation sur les trois notions, les limites de l'automatisation et les compétences acquises en conception de prompts, ingénierie pédagogique et validation technique.

## Annexe — Journal d'expérimentation
Pour chaque essai, consigner :
- date et version du skill ;
- prompt exact ;
- fichiers produits ;
- durée approximative ;
- tests réalisés et résultats ;
- erreurs relevées ;
- corrections apportées ;
- décision : conserver, modifier ou rejeter.
