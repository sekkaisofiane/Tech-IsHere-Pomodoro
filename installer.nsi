;NSIS Installer Script for Tech Is Here Pomodoro
;Created by Web IsHere - https://webishere.fr

!include "MUI2.nsh"
!include "FileFunc.nsh"
!include "WinVer.nsh"

;Informations générales
Name "Tech Is Here Pomodoro"
OutFile "TechIsHere-Pomodoro-Installer.exe"
Unicode True
InstallDir "$PROGRAMFILES\Tech Is Here Pomodoro"
InstallDirRegKey HKCU "Software\TechIsHerePomodoro" ""
RequestExecutionLevel admin

;Interface moderne
!define MUI_ABORTWARNING
!define MUI_ICON "assets\app.ico"
!define MUI_UNICON "assets\app.ico"
!define MUI_WELCOMEPAGE_TITLE_3LINES
;!define MUI_HEADERIMAGE
;!define MUI_HEADERIMAGE_BITMAP "assets\header.bmp"
;!define MUI_WELCOMEFINISHPAGE_BITMAP "assets\wizard.bmp"

;Variables d'installation
Var StartMenuFolder
Var CheckboxDesktop
Var CheckboxStartup

;Pages d'installation
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_LICENSE "LICENSE"
!insertmacro MUI_PAGE_COMPONENTS
!insertmacro MUI_PAGE_DIRECTORY

;Appeler la fonction de redimensionnement après l'initialisation de la page de bienvenue
!define MUI_CUSTOMFUNCTION_GUIINIT WindowResize

;Redimensionner et centrer la fenêtre pour afficher le texte complet
Function WindowResize
  FindWindow $0 "#32770" "" $HWNDPARENT
  ; Redimensionner la fenêtre (largeur x hauteur)
  System::Call 'User32::SetWindowPos(i $0, i 0, i 0, i 0, i 700, i 550, i 0x20) i r0'

  ; Centrer la fenêtre sur l'écran
  System::Call 'User32::GetSystemMetrics(i 0) i .r1' ; Largeur écran
  System::Call 'User32::GetSystemMetrics(i 1) i .r2' ; Hauteur écran
  System::Call 'User32::GetWindowRect(i $0, i .r3, i .r4, i .r5, i .r6)'
  IntOp $3 $1 - $5
  IntOp $3 $3 / 2
  IntOp $4 $2 - $6
  IntOp $4 $4 / 2
  System::Call 'User32::SetWindowPos(i $0, i 0, i $3, i $4, i 0, i 0, i 0x21) i r0'
FunctionEnd


;Page de menu démarrer personnalisée
!define MUI_STARTMENUPAGE_REGISTRY_ROOT "HKCU"
!define MUI_STARTMENUPAGE_REGISTRY_KEY "Software\TechIsHerePomodoro"
!define MUI_STARTMENUPAGE_REGISTRY_VALUENAME "Start Menu Folder"
!insertmacro MUI_PAGE_STARTMENU Application $StartMenuFolder

;Page d'installation personnalisée avec options
Page custom OptionsPage OptionsPageLeave
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH

;Page de désinstallation
!insertmacro MUI_UNPAGE_WELCOME
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_UNPAGE_FINISH

;Langues
!insertmacro MUI_LANGUAGE "French"
!insertmacro MUI_LANGUAGE "English"

;Informations de version
VIProductVersion "1.1.0.0"
VIAddVersionKey "ProductName" "Tech Is Here Pomodoro"
VIAddVersionKey "CompanyName" "Web IsHere"
VIAddVersionKey "LegalCopyright" "© 2025 Web IsHere"
VIAddVersionKey "FileDescription" "Tech Is Here Pomodoro Installer"
VIAddVersionKey "ProductVersion" "1.1.0"
VIAddVersionKey "FileVersion" "1.1.0"

;Sections d'installation
Section "Application principale" SecApp
  SectionIn RO

  SetOutPath "$INSTDIR"

  ;Créer le dossier d'installation
  CreateDirectory "$INSTDIR"

  ;Copier uniquement les fichiers essentiels depuis la version installer
  File "installer_version\app.py"
  File "installer_version\config.py"
  File "installer_version\timer_logic.py"
  File "installer_version\sound.py"
  File "installer_version\version.py"
  File "installer_version\LICENSE"
  File "installer_version\assets\app.ico"
  File "installer_version\assets\icon_timer.png"
  File "installer_version\run_app.vbs"

  ;Créer le fichier de désinstallation
  WriteUninstaller "$INSTDIR\Uninstall.exe"

  ;Enregistrer l'installation dans le registre
  WriteRegStr HKCU "Software\TechIsHerePomodoro" "" $INSTDIR
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\TechIsHerePomodoro" "DisplayName" "Tech Is Here Pomodoro"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\TechIsHerePomodoro" "UninstallString" "$INSTDIR\Uninstall.exe"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\TechIsHerePomodoro" "DisplayVersion" "1.1.0"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\TechIsHerePomodoro" "Publisher" "Web IsHere"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\TechIsHerePomodoro" "URLInfoAbout" "https://webishere.fr"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\TechIsHerePomodoro" "HelpLink" "https://webishere.fr"
  WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\TechIsHerePomodoro" "NoModify" 1
  WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\TechIsHerePomodoro" "NoRepair" 1

  ;Créer un script de lancement silencieux
  FileOpen $0 "$INSTDIR\run_app.vbs" w
  FileWrite $0 'Set WshShell = CreateObject("WScript.Shell")$\r$\n'
  FileWrite $0 'WshShell.Run chr(34) & "pythonw.exe" & chr(34) & " " & chr(34) & "$INSTDIR\app.py" & chr(34), 0$\r$\n'
  FileWrite $0 "Set WshShell = Nothing$\r$\n"
  FileClose $0

  ;Créer les raccourcis dans le menu démarrer
  !insertmacro MUI_STARTMENU_WRITE_BEGIN Application
    CreateDirectory "$SMPROGRAMS\$StartMenuFolder"
    CreateShortCut "$SMPROGRAMS\$StartMenuFolder\Tech Is Here Pomodoro.lnk" "$INSTDIR\run_app.vbs" "" "$INSTDIR\assets\app.ico" 0
    CreateShortCut "$SMPROGRAMS\$StartMenuFolder\Désinstaller.lnk" "$INSTDIR\Uninstall.exe" "" "$INSTDIR\assets\app.ico" 0
    CreateShortCut "$SMPROGRAMS\$StartMenuFolder\Site Web WebIsHere.lnk" "https://webishere.fr" "" "shell32.dll" 14
  !insertmacro MUI_STARTMENU_WRITE_END

  ;Créer le raccourci sur le bureau si demandé
  ${If} $CheckboxDesktop == 1
    CreateShortCut "$DESKTOP\Tech Is Here Pomodoro.lnk" "$INSTDIR\run_app.vbs" "" "$INSTDIR\assets\app.ico" 0
  ${EndIf}

  ;Ajouter au démarrage automatique si demandé
  ${If} $CheckboxStartup == 1
    CreateShortCut "$SMSTARTUP\Tech Is Here Pomodoro.lnk" "$INSTDIR\run_app.vbs" "" "$INSTDIR\assets\app.ico" 0
  ${EndIf}

SectionEnd

;Section optionnelle pour les raccourcis
Section "Raccourcis" SecShortcuts
  ;Cette section est gérée par la page des composants
SectionEnd

;Descriptions des sections
!insertmacro MUI_FUNCTION_DESCRIPTION_BEGIN
  !insertmacro MUI_DESCRIPTION_TEXT ${SecApp} "Installe l'application Tech Is Here Pomodoro sur votre ordinateur."
  !insertmacro MUI_DESCRIPTION_TEXT ${SecShortcuts} "Crée des raccourcis sur le bureau et dans le menu démarrer."
!insertmacro MUI_FUNCTION_DESCRIPTION_END

;Page d'options personnalisée
Function OptionsPage
  !insertmacro MUI_HEADER_TEXT "Options d'installation" "Choisissez les options d'installation supplémentaires"

  nsDialogs::Create 1018
  Pop $0

  ${If} $0 == error
    Abort
  ${EndIf}

  ;Case à cocher pour le raccourci bureau
  ${NSD_CreateCheckbox} 0 0 100% 12u "Créer un raccourci sur le bureau"
  Pop $CheckboxDesktop
  ${NSD_SetState} $CheckboxDesktop ${BST_CHECKED}

  ;Case à cocher pour le démarrage automatique
  ${NSD_CreateCheckbox} 0 20u 100% 12u "Lancer automatiquement au démarrage de Windows"
  Pop $CheckboxStartup
  ${NSD_SetState} $CheckboxStartup ${BST_UNCHECKED}

  ;Lien vers le site web
  ${NSD_CreateLabel} 0 50u 100% 12u "Pour plus d'informations, visitez notre site :"
  Pop $0

  ${NSD_CreateLink} 0 65u 100% 12u "https://webishere.fr"
  Pop $0
  ${NSD_OnClick} $0 WebLink

  nsDialogs::Show
FunctionEnd

Function OptionsPageLeave
  ;Récupérer l'état des cases à cocher
  ${NSD_GetState} $CheckboxDesktop $CheckboxDesktop
  ${NSD_GetState} $CheckboxStartup $CheckboxStartup
FunctionEnd

;Function pour ouvrir le lien web
Function WebLink
  ExecShell "open" "https://webishere.fr"
FunctionEnd

;Fonction d'initialisation
Function .onInit
  ;Vérifier si l'application est déjà installée
  ReadRegStr $R0 HKCU "Software\TechIsHerePomodoro" ""
  ${If} $R0 != ""
    MessageBox MB_YESNO|MB_ICONQUESTION "Tech Is Here Pomodoro semble déjà être installé. Voulez-vous continuer ?" IDYES continue
    Abort
  ${EndIf}

  continue:
  ;Définir la langue par défaut
  StrCpy $LANGUAGE "1036" ; Français par défaut

  ;Vérifier la version de Windows
  ${IfNot} ${AtLeastWin7}
    MessageBox MB_OK|MB_ICONSTOP "Tech Is Here Pomodoro nécessite Windows 7 ou une version plus récente."
    Abort
  ${EndIf}
FunctionEnd

;Fonction de désinstallation
Section "Uninstall"
  ;Supprimer les fichiers et dossiers
  Delete "$INSTDIR\Uninstall.exe"
  Delete "$INSTDIR\run_app.vbs"
  Delete "$INSTDIR\app.py"
  Delete "$INSTDIR\config.py"
  Delete "$INSTDIR\timer_logic.py"
  Delete "$INSTDIR\sound.py"
  Delete "$INSTDIR\version.py"
  Delete "$INSTDIR\LICENSE"
  Delete "$INSTDIR\assets\app.ico"
  Delete "$INSTDIR\assets\icon_timer.png"
  RMDir "$INSTDIR\assets"
  RMDir "$INSTDIR"

  ;Supprimer les raccourcis du menu démarrer
  !insertmacro MUI_STARTMENU_GETFOLDER Application $StartMenuFolder
  Delete "$SMPROGRAMS\$StartMenuFolder\Tech Is Here Pomodoro.lnk"
  Delete "$SMPROGRAMS\$StartMenuFolder\Désinstaller.lnk"
  Delete "$SMPROGRAMS\$StartMenuFolder\Site Web WebIsHere.lnk"
  RMDir "$SMPROGRAMS\$StartMenuFolder"

  ;Supprimer le raccourci du bureau
  Delete "$DESKTOP\Tech Is Here Pomodoro.lnk"

  ;Supprimer du démarrage automatique
  Delete "$SMSTARTUP\Tech Is Here Pomodoro.lnk"

  ;Nettoyer le registre
  DeleteRegKey HKCU "Software\TechIsHerePomodoro"
  DeleteRegKey HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\TechIsHerePomodoro"

  ;Message de confirmation
  MessageBox MB_OK "Tech Is Here Pomodoro a été désinstallé avec succès."
SectionEnd

;Fonction d'initialisation de la désinstallation
Function un.onInit
  MessageBox MB_ICONQUESTION|MB_YESNO|MB_DEFBUTTON2 "Êtes-vous sûr de vouloir désinstaller Tech Is Here Pomodoro ?" IDYES +2
  Abort
FunctionEnd