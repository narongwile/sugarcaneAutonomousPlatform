; NSIS Installer Script for Sugarcane Weighbridge System
; Compile with: makensis installer.nsi
; Requires NSIS (Nullsoft Scriptable Install System)
; Download: https://nsis.sourceforge.io/Download

!define APP_NAME "Sugarcane Weighbridge System"
!define APP_VERSION "1.0.0"
!define COMPANY_NAME "Sugarcane Weighbridge"
!define APP_EXE "SugarcaneWeighbridge.exe"
!define GUI_EXE "EmployeeGUI.exe"

Name "${APP_NAME}"
OutFile "SugarcaneWeighbridge_Setup.exe"
InstallDir "$PROGRAMFILES\${APP_NAME}"
RequestExecutionLevel admin

Page directory
Page instfiles

Section "Install"
    SetOutPath "$INSTDIR"
    
    ; Copy main executable
    File "dist\${APP_EXE}"
    
    ; Copy GUI executable
    File "dist\${GUI_EXE}"
    
    ; Copy configuration files
    SetOutPath "$INSTDIR\config"
    File /r "config\*"
    
    ; Copy frontend
    SetOutPath "$INSTDIR\frontend"
    File /r "frontend\*"
    
    ; Copy documentation
    File "readme.md"
    File "QUICK_START.md"
    File "WINDOWS_INSTALLATION.md"
    
    ; Copy schema
    File "schema.sql"
    
    ; Create data directories
    CreateDirectory "$INSTDIR\data"
    CreateDirectory "$INSTDIR\logs"
    CreateDirectory "$INSTDIR\captures"
    CreateDirectory "$INSTDIR\backups"
    
    ; Create Start Menu shortcuts
    CreateDirectory "$SMPROGRAMS\${APP_NAME}"
    CreateShortcut "$SMPROGRAMS\${APP_NAME}\${APP_NAME}.lnk" "$INSTDIR\${APP_EXE}"
    CreateShortcut "$SMPROGRAMS\${APP_NAME}\Employee GUI.lnk" "$INSTDIR\${GUI_EXE}"
    CreateShortcut "$SMPROGRAMS\${APP_NAME}\Uninstall.lnk" "$INSTDIR\Uninstall.exe"
    
    ; Create Desktop shortcut
    CreateShortcut "$DESKTOP\${APP_NAME}.lnk" "$INSTDIR\${APP_EXE}"
    
    ; Write uninstaller
    WriteUninstaller "$INSTDIR\Uninstall.exe"
    
    ; Write registry keys
    WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "DisplayName" "${APP_NAME}"
    WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "UninstallString" "$INSTDIR\Uninstall.exe"
    WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "Publisher" "${COMPANY_NAME}"
    WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "DisplayVersion" "${APP_VERSION}"
SectionEnd

Section "Uninstall"
    ; Remove files
    Delete "$INSTDIR\${APP_EXE}"
    Delete "$INSTDIR\${GUI_EXE}"
    Delete "$INSTDIR\Uninstall.exe"
    Delete "$INSTDIR\readme.md"
    Delete "$INSTDIR\QUICK_START.md"
    Delete "$INSTDIR\WINDOWS_INSTALLATION.md"
    Delete "$INSTDIR\schema.sql"
    RMDir /r "$INSTDIR\config"
    RMDir /r "$INSTDIR\frontend"
    RMDir /r "$INSTDIR\data"
    RMDir /r "$INSTDIR\logs"
    RMDir /r "$INSTDIR\captures"
    RMDir /r "$INSTDIR\backups"
    RMDir "$INSTDIR"
    
    ; Remove shortcuts
    RMDir /r "$SMPROGRAMS\${APP_NAME}"
    Delete "$DESKTOP\${APP_NAME}.lnk"
    
    ; Remove registry keys
    DeleteRegKey HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}"
SectionEnd

