# Présentation

Gestionnaire de tâches en ligne de commande, écrit en Python.
Mini-Projet du cours DevOps (chapitre 2, Git et GitHub). 

## Installation

    git clone https://github.com/Skan-sgh/Taskflow.git
    cd taskflow
    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Sous Windows, activez l'environnement avec .venv\Scripts\activate.

## Utilisation

    python -m taskflow.cli add "Réviser Git" --priority haute
    python -m taskflow.cli list
