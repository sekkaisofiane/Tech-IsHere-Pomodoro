# Changelog

Toutes les modifications notables apportées à ce projet seront documentées dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
et ce projet adhère à [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.0] - 2025-10-09

### Ajouté

- **Fonction d'import de session** : Import de données depuis fichiers CSV avec sélection via boîte de dialogue
- **Bouton de reset de session** : Réinitialisation complète des statistiques et du timer avec confirmation
- **Raccourcis clavier étendus** : Ctrl+I pour import, Ctrl+Shift+R pour reset de session
- **Indicateur visuel always-on-top** : Icône cadenas (🔒) indique quand la fenêtre est toujours visible
- **Interface bilingue** : Bouton de switch FR/EN avec support complet de traduction
- **Corrections de structure** : Réorganisation du projet avec app.py à la racine et suppression des imports relatifs problématiques
- **Gestion d'icône améliorée** : Support robuste des icônes pour l'interface Tkinter et l'exécutable PyInstaller
- **Nettoyage du projet** : Suppression des fichiers de développement temporaires pour préparation à la publication

### Modifié

- **Structure du projet** : Réorganisation complète pour respecter les bonnes pratiques Python
- **Gestion des imports** : Remplacement des imports relatifs par des imports absolus
- **Gestion des ressources** : Amélioration du support PyInstaller avec chemins dynamiques
- **Interface utilisateur** : Ajout de boutons dédiés pour les nouvelles fonctionnalités et indicateurs visuels

### Corrigé

- **Imports relatifs problématiques** : Résolution complète des erreurs d'import relatif
- **Structure de package inadéquate** : Correction de l'organisation du projet
- **Gestion des ressources** : Support fiable des icônes et assets dans l'exécutable

## [1.0.0] - 2025-01-09

### Ajouté

- **Timer Pomodoro complet** avec machine à états pour gérer les cycles travail/pause
- **Interface graphique Tkinter** avec thème automatique clair/sombre selon l'heure
- **Configuration personnalisable** avec persistance JSON dans le répertoire utilisateur
- **Statistiques de cycles** avec suivi automatique et export CSV
- **Notifications sonores** cross-platform (Windows: winsound, Unix: signal sonore système)
- **Raccourcis clavier** pour un contrôle rapide (Espace, Ctrl+R, Ctrl+S, Ctrl+T)
- **Fonction "Always on top"** pour maintenir la fenêtre visible
- **Tests unitaires** avec unittest pour la logique du timer et la persistance
- **Script de build PyInstaller** pour créer des exécutables one-file
- **Workflow CI/CD GitHub Actions** avec matrice multi-plateforme
- **Documentation complète** avec instructions d'installation et d'utilisation

### Fonctionnalités

- **Cycles configurables** : 25 minutes de travail, 5 minutes de pause courte, 15 minutes de pause longue
- **Transition automatique** après 4 cycles vers une pause longue
- **Persistance automatique** des paramètres et statistiques
- **Export des données** au format CSV pour analyse externe
- **Interface responsive** s'adaptant à l'heure de la journée
- **Support multi-plateforme** (Linux, macOS, Windows)
- **Zero dépendances externes** à l'exécution (bibliothèque standard uniquement)

### Technique

- Architecture modulaire avec séparation claire des responsabilités
- Utilisation de dataclasses pour la configuration et les statistiques
- Machine à états threadée pour la gestion précise du timing
- Interface callback pour découpler la logique métier de l'interface graphique
- Gestion d'erreurs robuste avec valeurs par défaut
- Code compatible PEP 8 avec annotations de type

### Déploiement

- **Exécutables autonomes** générés avec PyInstaller (--onefile --windowed)
- **Distribution multi-plateforme** via GitHub Actions
- **Vérification d'intégrité** avec sommes SHA256 pour chaque livrable
- **Installation simple** : aucun prérequis système supplémentaire

### Notes

Version initiale complète du projet Tech Is Here Pomodoro.
Application autonome fonctionnant uniquement avec la bibliothèque standard Python.
Convient pour une utilisation en environnement de développement ou de production.