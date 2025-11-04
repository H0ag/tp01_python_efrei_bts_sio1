# TP Python - Exercices

Ce projet contient plusieurs petits exercices Python regroupés dans une seule classe (`TP_Python`).
Chaque méthode correspond à un exercice différent, et le script principal les exécute successivement.

## Contenu des exercices

### 1. Exercice 1 — Liste et somme
Génère une liste de 0 à *n-1* et affiche la somme de tous les éléments.

### 2. Exercice 2 — Informations utilisateur
Demande le nom, prénom et année de naissance, puis calcule l’âge.

### 3. Exercice 3 — Table de multiplication
Affiche la table de multiplication d’un nombre saisi jusqu’à 9.

### 4. Exercice 4 — Rectangle d’étoiles
Affiche un rectangle d’étoiles selon la hauteur et la largeur données.

### 5. Exercice 5 — Jeu du nombre mystère
Un petit jeu où l’utilisateur doit deviner un nombre aléatoire avec un nombre limité de tentatives.
Les valeurs minimales, maximales et le nombre d’essais sont chargés depuis un fichier `.env`.

---

## Configuration

Créer un fichier `.env` à la racine du projet avec le contenu suivant :

```env
min_value=1
max_value=50
max_tries=5
```

---

## Exécution

```bash
python3 main.py
```

Le programme posera les questions une par une dans le terminal.

---

## Dépendances

- Python 3.8 ou supérieur
- `python-dotenv` pour la gestion du fichier `.env`

Installation :
```bash
pip3 install python-dotenv
```

---

## Structure du projet

```
main.py
.env
README.md
```

---

## Auteur

Projet simple d’exercices Python d’apprentissage [Efrei Paris](https://www.efrei.fr).
