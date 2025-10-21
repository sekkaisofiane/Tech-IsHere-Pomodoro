"""
Tech Is Here Pomodoro - Application de timer Pomodoro en Python.

Ce package contient une application complète de timer Pomodoro avec :
- Interface graphique Tkinter
- Machine à états pour la gestion du temps
- Configuration persistante
- Notifications sonores cross-platform
- Tests unitaires complets

Modules principaux :
- app : Interface utilisateur graphique
- timer_logic : Logique de l'automate à états fini
- config : Gestion de la configuration et des statistiques
- sound : Notifications sonores
- version : Informations de version

Pour lancer l'application :
    python -m tech_ishere_pomodoro.src

Pour les tests :
    python -m unittest discover tests/
"""

__version__ = "1.0.0"
__author__ = "Tech Is Here — Sofiane SEKKAI"
__all__ = ["src"]