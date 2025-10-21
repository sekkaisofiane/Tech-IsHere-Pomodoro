# Tech Is Here Pomodoro

Un timer Pomodoro simple et efficace créé avec Python et Tkinter.

## Fonctionnalités

- **Timer Pomodoro classique** : 25 minutes de travail suivies de 5 minutes de pause
- **Pauses longues configurables** : 15 minutes après 4 cycles complets
- **Interface graphique intuitive** avec Tkinter
- **Thème automatique** : mode clair/sombre selon l'heure de la journée
- **Raccourcis clavier** pour un contrôle rapide
- **Notifications sonores** optionnelles (support Windows et Unix)
- **Statistiques de cycles** avec persistance automatique
- **Export CSV** des statistiques d'utilisation
- **Import de session** depuis fichiers CSV pour restaurer les données
- **Reset de session** pour recommencer à zéro avec confirmation
- **Fenêtre toujours visible** (toggle avec Ctrl+T)
- **Configuration personnalisable** via fichier JSON

## Installation

### Prérequis

- Python 3.10 ou supérieur
- Aucun dépendance externe à l'exécution (utilise uniquement la bibliothèque standard)

### Utilisation locale

Le projet est conçu pour un usage local direct. Aucun dépôt GitHub n'est nécessaire.

```bash
# Naviguer vers le répertoire du projet
cd "C:\Users\Sofiane\Desktop\Tech IsHere\OSSTechIsHere\tech_ishere_pomodoro"

# Lancer l'application
python app.py
```

## Utilisation simple

### Structure du projet

Le projet contient tous les fichiers nécessaires dans un seul répertoire :

- `app.py` - Application principale avec interface graphique
- `config.py` - Gestion de la configuration utilisateur
- `timer_logic.py` - Logique du minuteur Pomodoro
- `sound.py` - Gestion des notifications sonores
- `version.py` - Informations de version
- `assets/` - Ressources (icônes, exemples CSV)
- `README.md` - Cette documentation

## Utilisation

### Lancement

```bash
python app.py
```

### Raccourcis clavier

- **Espace** : Démarrer/Pauser le timer
- **Ctrl+R** : Réinitialiser le timer
- **Ctrl+S** : Passer au cycle suivant
- **Ctrl+T** : Basculer "Toujours visible"
- **Ctrl+I** : Importer une session depuis un fichier CSV
- **Ctrl+Shift+R** : Réinitialiser complètement la session

### Menu

- **File > Import Session** : Importer des données de session depuis un fichier CSV
- **File > Export Stats as CSV** : Exporter les statistiques au format CSV
- **File > Reset Session** : Réinitialiser complètement la session avec confirmation
- **File > Exit** : Quitter l'application

## Configuration

La configuration est automatiquement sauvegardée dans votre répertoire utilisateur (`~/.techishere_pomodoro.json`).

Vous pouvez personnaliser :
- Durée du travail (par défaut : 25 minutes)
- Durée des pauses courtes (par défaut : 5 minutes)
- Durée des pauses longues (par défaut : 15 minutes)
- Nombre de cycles avant une pause longue (par défaut : 4)
- Activation des notifications sonores (par défaut : désactivé)

## Création d'exécutable (optionnel)

Pour créer un fichier exécutable autonome :

```bash
# Installer PyInstaller si nécessaire
pip install pyinstaller

# Créer l'exécutable
py -m PyInstaller -F -w -n "TechIsHere-Pomodoro" -i assets\app.ico --clean --add-data "assets;assets" app.py
```

L'exécutable sera créé dans le dossier `dist/`.

## Support

- **Plateformes** : Linux, macOS, Windows
- **Python** : 3.10+
- **Interface graphique** : Tkinter (incluse avec Python)

## Licence

MIT License - voir le fichier [LICENSE](LICENSE) pour plus de détails.

## Auteur

2025 Tech Is Here — Sofiane SEKKAI

## Version

Version actuelle : 1.0.0

---

*Tech Is Here Pomodoro* - Un outil simple et efficace pour booster votre productivité !