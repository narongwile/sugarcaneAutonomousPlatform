# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for Sugarcane Weighbridge System - Main Server
Build with: pyinstaller SugarcaneWeighbridge.spec
"""

import sys
from pathlib import Path

block_cipher = None

# Application name
app_name = 'SugarcaneWeighbridge'

# Collect all data files and directories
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

# Hidden imports - modules that PyInstaller might miss
hiddenimports = [
    # FastAPI and Uvicorn
    'uvicorn.lifespan.on',
    'uvicorn.lifespan.off',
    'uvicorn.protocols.websockets.auto',
    'uvicorn.protocols.http.auto',
    'uvicorn.loops.auto',
    'uvicorn.logging',
    'fastapi',
    'starlette',
    'pydantic',
    'pydantic_settings',
    
    # WebSocket
    'websockets',
    'websockets.server',
    'websockets.client',
    
    # Database
    'sqlite3',
    'aiosqlite',
    
    # Hardware
    'serial',
    'serial.tools.list_ports',
    'cv2',
    'numpy',
    'paddleocr',
    
    # Reporting
    'pandas',
    'matplotlib',
    'matplotlib.pyplot',
    'matplotlib.backends.backend_agg',
    
    # Configuration
    'yaml',
    
    # HTTP client
    'aiohttp',
    'requests',
    
    # Monitoring
    'prometheus_client',
    
    # Logging
    'logging.handlers',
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
    excludes=[
        'tkinter',  # Not needed for server
        'matplotlib.tests',
        'pandas.tests',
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
    upx=True,  # Use UPX compression (if available)
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,  # Keep console for logs
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,  # Add icon.ico if available
)

