"""
py2app setup script for the Employee GUI application
Build with: python3 setup_gui.py py2app
"""

from setuptools import setup
import platform
import os

APP = ['gui/employee_gui.py']
DATA_FILES = []
PACKAGES = [
    'tkinter',
    'requests',
    'websocket',
]

# Options for py2app
OPTIONS = {
    'argv_emulation': True,
    'packages': PACKAGES,
    'iconfile': 'icon.icns' if os.path.exists('icon.icns') else None,
    'plist': {
        'CFBundleName': 'EmployeeGUI',
        'CFBundleDisplayName': 'Employee GUI',
        'CFBundleGetInfoString': "Sugarcane Weighbridge Employee Interface",
        'CFBundleIdentifier': "com.sugarcane.weighbridge.gui",
        'CFBundleVersion': "1.0.0",
        'CFBundleShortVersionString': "1.0.0",
        'NSHumanReadableCopyright': u"Copyright © 2025, All Rights Reserved"
    }
}

setup(
    app=APP,
    name='EmployeeGUI',
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
