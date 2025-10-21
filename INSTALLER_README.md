# Guide d'installation - Tech Is Here Pomodoro

## Prérequis

Pour créer l'installer, vous devez avoir **NSIS (Nullsoft Scriptable Install System)** installé sur votre système.

### Installation de NSIS

1. Téléchargez NSIS depuis : https://nsis.sourceforge.io/
2. Installez-le avec les options par défaut
3. Assurez-vous que `makensis.exe` soit dans votre PATH

## Création de l'installer

### Méthode automatique (recommandée)

1. Double-cliquez sur `build_installer.bat`
2. Le script va automatiquement :
   - Vérifier la présence de NSIS
   - Compiler l'installer
   - Placer le résultat dans `installer_output/`

### Méthode manuelle

```bash
# Compiler l'installer
makensis.exe installer.nsi

# L'installer sera créé sous le nom : TechIsHere-Pomodoro-Installer.exe
```

## Fonctionnalités de l'installer

L'installer créé inclut les fonctionnalités suivantes :

### ✅ Pages d'installation

- **Page de bienvenue** avec logo WebIsHere
- **Page de licence** (Licence MIT)
- **Page des composants** (Application principale + Raccourcis)
- **Page du dossier d'installation** (choix personnalisé)
- **Page du menu démarrer** (choix du dossier)
- **Page d'options personnalisées** :
  - Créer un raccourci sur le bureau
  - Lancer automatiquement au démarrage de Windows
  - Lien vers https://webishere.fr
- **Page de confirmation d'installation**

### ✅ Options d'installation

- **Installation standard** : `$PROGRAMFILES\Tech Is Here Pomodoro`
- **Installation personnalisée** : Choix du dossier
- **Raccourcis créés** :
  - Menu démarrer : `Tech Is Here Pomodoro.lnk`
  - Bureau : `Tech Is Here Pomodoro.lnk` (optionnel)
  - Démarrage automatique (optionnel)
- **Désinstallation propre** via le panneau de configuration Windows

### ✅ Intégration système

- **Registre Windows** : Entrées de désinstallation
- **Support multilingue** : Français et Anglais
- **Vérification de version** : Windows 7+
- **Désinstallation complète** : Nettoie tous les fichiers et entrées registre

## Distribution

L'installer généré (`TechIsHere-Pomodoro-Installer.exe`) peut être distribué directement aux utilisateurs. Il est autonome et n'a pas besoin d'autres fichiers.

## Support

- **Site web** : https://webishere.fr
- **Version** : 1.1.0
- **Auteur** : Web IsHere - Sofiane SEKKAI

## Résolution de problèmes

### Erreur : "NSIS n'est pas installé"

1. Installez NSIS depuis le site officiel
2. Redémarrez votre ordinateur
3. Relancez le script de build

### Erreur : "Fichier installer.nsi introuvable"

1. Assurez-vous d'être dans le bon répertoire
2. Vérifiez que le fichier `installer.nsi` existe

### L'application ne se lance pas après installation

1. Vérifiez que Python 3.10+ est installé
2. Lancez l'application manuellement depuis le menu démarrer
3. Vérifiez les permissions d'exécution

## Fichiers inclus dans l'installer

L'installer contient tous les fichiers nécessaires :
- `app.py` - Application principale
- `config.py` - Configuration
- `timer_logic.py` - Logique du timer
- `sound.py` - Notifications sonores
- `version.py` - Informations de version
- `assets/` - Ressources (icônes, etc.)
- `README.md` - Documentation
- `LICENSE` - Licence MIT

## Personnalisation

Pour personnaliser l'installer :

1. Modifiez `installer.nsi` selon vos besoins
2. Mettez à jour les chemins des icônes dans `assets/`
3. Recompilez avec `build_installer.bat`

## Auteur

Créé par **Web IsHere** - https://webishere.fr
© 2025 Web IsHere. Tous droits réservés.