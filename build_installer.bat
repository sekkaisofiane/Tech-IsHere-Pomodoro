@echo off
REM Script de build pour l'installer Tech Is Here Pomodoro
REM Créé par Web IsHere - https://webishere.fr

echo ========================================
echo Tech Is Here Pomodoro - Build Installer
echo ========================================
echo.

REM Vérifier si NSIS est installé
if not exist "%PROGRAMFILES%\NSIS\makensis.exe" (
    if not exist "%PROGRAMFILES(x86)%\NSIS\makensis.exe" (
        echo ERREUR: NSIS n'est pas installé!
        echo.
        echo Veuillez installer NSIS depuis: https://nsis.sourceforge.io/
        echo Puis relancer ce script.
        pause
        exit /b 1
    ) else (
        set "NSIS_PATH=%PROGRAMFILES(x86)%\NSIS"
    )
) else (
    set "NSIS_PATH=%PROGRAMFILES%\NSIS"
)

echo NSIS trouvé: %NSIS_PATH%
echo.

REM Vérifier si le fichier installer.nsi existe
if not exist "installer.nsi" (
    echo ERREUR: installer.nsi n'existe pas!
    echo.
    echo Assurez-vous d'être dans le bon répertoire.
    pause
    exit /b 1
)

REM Créer le répertoire de sortie
if not exist "installer_output" mkdir "installer_output"

echo Compilation de l'installer...
echo.

REM Compiler l'installer
"%NSIS_PATH%\makensis.exe" /V2 "installer.nsi"

REM Vérifier si la compilation a réussi
if exist "TechIsHere-Pomodoro-Installer.exe" (
    echo.
    echo ========================================
    echo SUCCES: Installer créé avec succès!
    echo ========================================
    echo.
    echo L'installer a été créé: TechIsHere-Pomodoro-Installer.exe
    echo.
    echo Déplacement vers le répertoire de sortie...
    move "TechIsHere-Pomodoro-Installer.exe" "installer_output\"
    echo.
    echo L'installer est maintenant disponible dans: installer_output\TechIsHere-Pomodoro-Installer.exe
    echo.
    echo Vous pouvez maintenant distribuer cet installer.
    echo.

) else (
    echo.
    echo ========================================
    echo ERREUR: Échec de la compilation!
    echo ========================================
    echo.
    echo Vérifiez le script installer.nsi pour les erreurs.
    echo.
)

echo Appuyez sur une touche pour continuer...
pause >nul