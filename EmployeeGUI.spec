# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for Employee GUI Application
Build with: pyinstaller EmployeeGUI.spec
"""

import sys
from pathlib import Path

block_cipher = None

# Application name
app_name = 'EmployeeGUI'

# GUI doesn't need all the server files
datas = [
    # Add any GUI-specific data files here
]

# Hidden imports for GUI
hiddenimports = [
    'tkinter',
    'tkinter.ttk',
    'tkinter.messagebox',
    'tkinter.scrolledtext',
    'tkinter.filedialog',
    'tkinter.font',
    'tkinter.constants',
    'requests',
    'websocket',
    'websocket-client',
    'threading',
    'json',
    'datetime',
    'logging',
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
    excludes=[
        'fastapi',  # Not needed for GUI
        'uvicorn',
        'cv2',  # Not needed for GUI
        'paddleocr',
        'pandas',
        'matplotlib',
    ],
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
    name=app_name,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # Windowed application (no console)
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,  # Add icon.ico if available
)

