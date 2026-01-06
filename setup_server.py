"""
py2app setup script for the main server application
Build with: python3 setup_server.py py2app
"""

from setuptools import setup
import platform
import os

APP = ['main.py']
DATA_FILES = [
    'schema.sql',
    'readme.md',
    ('frontend', ['frontend/index.html']),
    ('config', ['config/settings.yaml']),
]
PACKAGES = [
    'fastapi',
    'uvicorn',
    'websockets',
    'pydantic',
    'starlette',
    'api',
    'core',
    'hardware',
    'monitoring',
    'reports',
    'auth',
    'integrations',
    'utils',
    'cv2',
    'numpy',
    'paddleocr',
    'pandas',
    'matplotlib',
    'yaml',
    'serial',
    'aiohttp',
    'requests',
]

# Options for py2app
OPTIONS = {
    'argv_emulation': True,
    'packages': PACKAGES,
    'iconfile': 'icon.icns' if platform.system() == 'Darwin' and os.path.exists('icon.icns') else None,
    'plist': {
        'CFBundleName': 'SugarcaneWeighbridgeServer',
        'CFBundleDisplayName': 'Sugarcane Weighbridge Server',
        'CFBundleGetInfoString': "Sugarcane Weighbridge Automation Server",
        'CFBundleIdentifier': "com.sugarcane.weighbridge.server",
        'CFBundleVersion': "1.0.0",
        'CFBundleShortVersionString': "1.0.0",
        'NSHumanReadableCopyright': u"Copyright © 2025, All Rights Reserved"
    }
}

setup(
    app=APP,
    name='SugarcaneWeighbridgeServer',
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
