#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build script for creating Windows executable installer
สร้างไฟล์ติดตั้ง .exe สำหรับ Windows
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path

def check_pyinstaller():
    """Check if PyInstaller is installed"""
    try:
        import PyInstaller
        return True
    except ImportError:
        print("PyInstaller not found. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        return True

def create_spec_file():
    """Create PyInstaller spec file for the application"""
    spec_content = """# -*- mode: python ; coding: utf-8 -*-
# PyInstaller spec file for Sugarcane Weighbridge System

import sys
from pathlib import Path

block_cipher = None

# Collect all data files
datas = [
    ('frontend', 'frontend'),
    ('config', 'config'),
    ('api', 'api'),
    ('core', 'core'),
    ('hardware', 'hardware'),
    ('monitoring', 'monitoring'),
    ('reports', 'reports'),
    ('auth', 'auth'),
    ('integrations', 'integrations'),
    ('schema.sql', '.'),
]

# Hidden imports (modules that PyInstaller might miss)
hiddenimports = [
    'uvicorn.lifespan.on',
    'uvicorn.lifespan.off',
    'uvicorn.protocols.websockets.auto',
    'uvicorn.protocols.http.auto',
    'uvicorn.loops.auto',
    'uvicorn.logging',
    'websockets',
    'paddleocr',
    'cv2',
    'numpy',
    'pandas',
    'matplotlib',
    'yaml',
    'sqlite3',
    'serial',
    'aiohttp',
    'fastapi',
    'pydantic',
    'starlette',
    'pydantic_settings',
    'PIL',
    'PIL._tkinter_finder',
]

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='SugarcaneWeighbridge',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,  # Set to False for windowed app
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='icon.ico' if os.path.exists('icon.ico') else None,
)
"""
    
    with open('SugarcaneWeighbridge.spec', 'w', encoding='utf-8') as f:
        f.write(spec_content)
    
    print("✓ Created PyInstaller spec file")

def create_gui_spec_file():
    """Create PyInstaller spec file for GUI application"""
    spec_content = """# -*- mode: python ; coding: utf-8 -*-
# PyInstaller spec file for Employee GUI

import sys
from pathlib import Path

block_cipher = None

# Collect data files
datas = []

# Hidden imports for GUI
hiddenimports = [
    'tkinter',
    'tkinter.ttk',
    'tkinter.messagebox',
    'tkinter.scrolledtext',
    'requests',
    'websocket',
    'websocket-client',
    'json',
    'threading',
]

a = Analysis(
    ['gui/employee_gui.py'],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='EmployeeGUI',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # Windowed GUI app
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='icon.ico' if os.path.exists('icon.ico') else None,
)
"""
    
    with open('EmployeeGUI.spec', 'w', encoding='utf-8') as f:
        f.write(spec_content)
    
    print("✓ Created GUI PyInstaller spec file")

def create_installer_script():
    """Create NSIS installer script"""
    nsis_script = """
; NSIS Installer Script for Sugarcane Weighbridge System
; Requires NSIS (Nullsoft Scriptable Install System)

!define APP_NAME "Sugarcane Weighbridge System"
!define APP_VERSION "1.0.0"
!define COMPANY_NAME "Sugarcane Weighbridge"
!define APP_EXE "SugarcaneWeighbridge.exe"
!define GUI_EXE "EmployeeGUI.exe"

Name "${APP_NAME}"
OutFile "SugarcaneWeighbridge_Setup.exe"
InstallDir "$PROGRAMFILES\\${APP_NAME}"
RequestExecutionLevel admin

Page directory
Page instfiles

Section "Install"
    SetOutPath "$INSTDIR"
    
    ; Copy main executable
    File "dist\\${APP_EXE}"
    
    ; Copy GUI executable
    File "dist\\${GUI_EXE}"
    
    ; Copy configuration files
    SetOutPath "$INSTDIR\\config"
    File /r "config\\*"
    
    ; Copy frontend
    SetOutPath "$INSTDIR\\frontend"
    File /r "frontend\\*"
    
    ; Copy documentation
    File "readme.md"
    File "QUICK_START.md"
    
    ; Create data directories
    CreateDirectory "$INSTDIR\\data"
    CreateDirectory "$INSTDIR\\logs"
    CreateDirectory "$INSTDIR\\captures"
    CreateDirectory "$INSTDIR\\backups"
    
    ; Create Start Menu shortcuts
    CreateDirectory "$SMPROGRAMS\\${APP_NAME}"
    CreateShortcut "$SMPROGRAMS\\${APP_NAME}\\${APP_NAME}.lnk" "$INSTDIR\\${APP_EXE}"
    CreateShortcut "$SMPROGRAMS\\${APP_NAME}\\Employee GUI.lnk" "$INSTDIR\\${GUI_EXE}"
    CreateShortcut "$SMPROGRAMS\\${APP_NAME}\\Uninstall.lnk" "$INSTDIR\\Uninstall.exe"
    
    ; Create Desktop shortcut
    CreateShortcut "$DESKTOP\\${APP_NAME}.lnk" "$INSTDIR\\${APP_EXE}"
    
    ; Write uninstaller
    WriteUninstaller "$INSTDIR\\Uninstall.exe"
    
    ; Write registry keys
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}" "DisplayName" "${APP_NAME}"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}" "UninstallString" "$INSTDIR\\Uninstall.exe"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}" "Publisher" "${COMPANY_NAME}"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}" "DisplayVersion" "${APP_VERSION}"
SectionEnd

Section "Uninstall"
    ; Remove files
    Delete "$INSTDIR\\${APP_EXE}"
    Delete "$INSTDIR\\${GUI_EXE}"
    Delete "$INSTDIR\\Uninstall.exe"
    RMDir /r "$INSTDIR"
    
    ; Remove shortcuts
    RMDir /r "$SMPROGRAMS\\${APP_NAME}"
    Delete "$DESKTOP\\${APP_NAME}.lnk"
    
    ; Remove registry keys
    DeleteRegKey HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}"
SectionEnd
"""
    
    with open('installer.nsi', 'w', encoding='utf-8') as f:
        f.write(nsis_script)
    
    print("✓ Created NSIS installer script")

def build_executables():
    """Build executables using PyInstaller"""
    print("\n" + "="*60)
    print("Building Windows Executables")
    print("="*60 + "\n")
    
    # Build main server executable
    print("Building main server executable...")
    subprocess.check_call([
        sys.executable, "-m", "PyInstaller",
        "--clean",
        "--noconfirm",
        "SugarcaneWeighbridge.spec"
    ])
    
    # Build GUI executable
    print("\nBuilding GUI executable...")
    subprocess.check_call([
        sys.executable, "-m", "PyInstaller",
        "--clean",
        "--noconfirm",
        "EmployeeGUI.spec"
    ])
    
    print("\n✓ Build complete!")
    print("Executables are in the 'dist' folder")

def create_readme():
    """Create build instructions README"""
    readme = """# Building Windows Executable Installer

## Prerequisites

1. **Python 3.8+** installed on Windows
2. **PyInstaller** for creating executables
3. **NSIS** (optional, for creating installer)

## Installation Steps

### 1. Install Dependencies

```bash
pip install pyinstaller
pip install -r requirements.txt
```

### 2. Build Executables

Run the build script:

```bash
python build_windows.py
```

Or manually:

```bash
# Build main server
pyinstaller --clean --noconfirm SugarcaneWeighbridge.spec

# Build GUI
pyinstaller --clean --noconfirm EmployeeGUI.spec
```

### 3. Create Installer (Optional)

If you have NSIS installed:

```bash
makensis installer.nsi
```

This will create `SugarcaneWeighbridge_Setup.exe`

## Output

- **dist/SugarcaneWeighbridge.exe** - Main server executable
- **dist/EmployeeGUI.exe** - GUI application executable
- **SugarcaneWeighbridge_Setup.exe** - Full installer (if NSIS used)

## Distribution

### For Users (Simple Distribution)

1. Copy the entire `dist` folder
2. Include `config` folder with settings
3. Include `frontend` folder
4. Create `data`, `logs`, `captures`, `backups` folders
5. Include `readme.md` and `QUICK_START.md`

### For Users (Installer)

1. Run `SugarcaneWeighbridge_Setup.exe`
2. Follow installation wizard
3. Application will be installed in Program Files
4. Shortcuts will be created

## Configuration

After installation, users need to:

1. Edit `config/settings.yaml` for hardware settings
2. Configure serial port (COM1, COM2, etc.)
3. Configure ESP32 IP address
4. Configure camera settings

## Troubleshooting

### "Missing DLL" errors
- Install Visual C++ Redistributable: https://aka.ms/vs/17/release/vc_redist.x64.exe

### "Module not found" errors
- Check hiddenimports in spec file
- Rebuild with --debug flag

### Large executable size
- Normal - includes Python runtime and all dependencies
- Consider using --onedir instead of --onefile for smaller size

## File Structure After Build

```
dist/
├── SugarcaneWeighbridge.exe    # Main server
├── EmployeeGUI.exe             # GUI application
└── [supporting files]

build/                          # Temporary build files
SugarcaneWeighbridge.spec       # PyInstaller spec
EmployeeGUI.spec                # GUI spec
installer.nsi                   # NSIS installer script
"""
    
    with open('BUILD_WINDOWS.md', 'w', encoding='utf-8') as f:
        f.write(readme)
    
    print("✓ Created build instructions")

def main():
    """Main build process"""
    print("="*60)
    print("Sugarcane Weighbridge System - Windows Build Script")
    print("="*60)
    print()
    
    # Check PyInstaller
    if not check_pyinstaller():
        print("Error: Could not install PyInstaller")
        sys.exit(1)
    
    # Create necessary directories
    os.makedirs('dist', exist_ok=True)
    os.makedirs('build', exist_ok=True)
    
    # Create spec files
    create_spec_file()
    create_gui_spec_file()
    
    # Create installer script
    create_installer_script()
    
    # Create documentation
    create_readme()
    
    # Ask user if they want to build
    print("\nReady to build executables?")
    response = input("Type 'yes' to continue, or 'no' to exit: ")
    
    if response.lower() in ['yes', 'y']:
        build_executables()
    else:
        print("\nBuild files created. Run manually when ready:")
        print("  python -m PyInstaller SugarcaneWeighbridge.spec")
        print("  python -m PyInstaller EmployeeGUI.spec")
    
    print("\n" + "="*60)
    print("Build script complete!")
    print("="*60)

if __name__ == "__main__":
    main()

