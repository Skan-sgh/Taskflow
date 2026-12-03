# Présentation

Gestionnaire de tâches en ligne de commande, écrit en Python 3.10+
avec la bibliothèque standard (argparse, json) et pytest pour les tests.
Projet du cours DevOps (chapitre 2, Git et GitHub).

## Installation

    git clone https://github.com/Skan-sgh/Taskflow.git
    cd taskflow
    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Sous Windows, activez l'environnement avec .venv\Scripts\activate.

## Utilisation

Toutes les commandes se lancent depuis la racine du dépôt.

    python -m taskflow.cli add "Réviser Git" --priority haute
    python -m taskflow.cli list
    python -m taskflow.cli list --pending
    python -m taskflow.cli done 1
    python -m taskflow.cli delete 1
    python -m taskflow.cli search git
    python -m taskflow.cli stats

Les priorités possibles sont basse, normale et haute. Les tâches sont
enregistrées dans le fichier tasks.json, créé au premier ajout.

## Tests

    pytest

## Organisation de l'équipe

- Une issue par fonctionnalité, une branche feature/... par issue.
- Aucune modification directe sur main : tout passe par une Pull Request
  relue et approuvée par l'autre membre de l'équipe.
- Messages de commit au format type: description (feat, fix, docs, chore).

## Équipe

- Mainteneur : @Skan-sgh
- Contributeur : @Lina-Chargui
