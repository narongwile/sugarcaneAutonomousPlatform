# utils/platform_utils.py
"""
Platform utilities for cross-platform compatibility
รองรับหลายแพลตฟอร์ม: macOS, Windows, Linux
"""
import platform
import sys
import os
from typing import Optional, List

def get_platform() -> str:
    """Get current platform name"""
    return platform.system().lower()

def is_macos() -> bool:
    """Check if running on macOS"""
    return platform.system() == 'Darwin'

def is_windows() -> bool:
    """Check if running on Windows"""
    return platform.system() == 'Windows'

def is_linux() -> bool:
    """Check if running on Linux"""
    return platform.system() == 'Linux'

def get_macos_version() -> Optional[tuple]:
    """Get macOS version as tuple (major, minor, patch)"""
    if not is_macos():
        return None
    
    try:
        version_str = platform.mac_ver()[0]
        if version_str:
            parts = version_str.split('.')
            return tuple(int(p) for p in parts[:3])
    except Exception:
        pass
    
    return None

def check_macos_compatibility() -> bool:
    """
    Check if macOS version is compatible
    macOS Ventura 13.7.8 should be compatible with most libraries
    """
    if not is_macos():
        return True  # Not macOS, assume compatible
    
    version = get_macos_version()
    if not version:
        return True  # Can't determine version, assume compatible
    
    # macOS Ventura is 13.x.x
    # Allow 13.0.0 and above
    return version[0] >= 13

def get_default_serial_port() -> str:
    """Get default serial port path based on platform"""
    if is_windows():
        return 'COM1'
    elif is_macos():
        # macOS uses /dev/tty.* or /dev/cu.*
        # Try to find available ports
        possible_ports = [
            '/dev/tty.usbserial-*',
            '/dev/tty.usbmodem*',
            '/dev/cu.usbserial-*',
            '/dev/cu.usbmodem*',
        ]
        # Return a common default, actual port should be configured
        return '/dev/tty.usbserial-0001'
    elif is_linux():
        return '/dev/ttyUSB0'
    else:
        return '/dev/ttyUSB0'

def find_available_serial_ports() -> List[str]:
    """Find available serial ports on the system"""
    import serial.tools.list_ports
    
    ports = []
    try:
        for port in serial.tools.list_ports.comports():
            ports.append(port.device)
    except Exception:
        pass
    
    return ports

def get_home_directory() -> str:
    """Get user home directory"""
    return os.path.expanduser('~')

def get_app_data_directory() -> str:
    """Get application data directory based on platform"""
    if is_windows():
        return os.path.join(os.getenv('APPDATA', ''), 'SugarcaneWeighbridge')
    elif is_macos():
        return os.path.join(
            os.path.expanduser('~'),
            'Library',
            'Application Support',
            'SugarcaneWeighbridge'
        )
    else:  # Linux
        return os.path.join(
            os.path.expanduser('~'),
            '.sugarcane_weighbridge'
        )

def ensure_directory(path: str):
    """Ensure directory exists, create if not"""
    os.makedirs(path, exist_ok=True)

