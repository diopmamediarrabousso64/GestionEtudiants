# Gestion d'Étudiants

## Présentation du Projet

Cet apllication est une application en ligne de commande développée en Python permettant de gérer une liste d'étudiants. Il offre des fonctionnalités de base pour ajouter, lister, rechercher et supprimer des étudiants à partir d'une source de données locale (fichier texte).

## Fonctionnalités

- **Ajout d'étudiants :** Possibilité d'ajouter de nouveaux étudiants avec leurs informations (nom, prénom, âge, classe, etc.).
- **Consultation :** Affichage de la liste complète des étudiants.
- **Sauvegarde des données :** Les données des étudiants sont conservées et lues depuis le fichier `data/etudiants.txt`.

## Structure du Projet

- `main.py` : Point d'entrée principal de l'application.
- `etudiant.py` : Contient la définition de la classe ou de la structure de données représentant un étudiant.
- `utils.py` : Fonctions utilitaires (lecture/écriture de fichiers, formatage des données, etc.).
- `data/etudiants.txt` : Fichier de base de données (format texte) pour le stockage des étudiants.
- `requirements.txt` : Liste des dépendances du projet (si des bibliothèques externes sont utilisées).

## Prérequis

- Python 3.x installé sur votre machine.

## Installation et Utilisation

1. Clonez ce dépôt.
2. Installez les dépendances éventuelles (si ajoutées plus tard) avec : `pip install -r requirements.txt`.
3. Lancez l'application avec la commande : `python main.py`.
