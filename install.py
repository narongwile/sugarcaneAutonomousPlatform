# install.py
import os
import sys
import subprocess
import platform

def check_python_version():
    """Ensure Python 3.9+ is installed"""
    if sys.version_info < (3, 9):
        print("Error: Python 3.9 or higher is required")
        sys.exit(1)
    print("✓ Python version OK")

def install_system_dependencies():
    """Install system-level dependencies"""
    system = platform.system()
    
    if system == "Windows":
        print("Installing Windows dependencies...")
        # Install Visual C++ Redistributable if needed
        subprocess.run([
            "powershell",
            "-Command",
            "Start-Process -FilePath 'vc_redist.x64.exe' -Wait"
        ])
    
    elif system == "Linux":
        print("Installing Linux dependencies...")
        subprocess.run([
            "sudo", "apt-get", "update"
        ])
        subprocess.run([
            "sudo", "apt-get", "install", "-y",
            "python3-dev",
            "libusb-1.0-0",
            "libopencv-dev",
            "python3-opencv"
        ])
    
    print("✓ System dependencies installed")

def create_directory_structure():
    """Create required directories"""
    directories = [
        'data',
        'backups',
        'logs',
        'config',
        'reports',
        'images/first_weight',
        'images/second_weight',
        'temp'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    
    print("✓ Directory structure created")

def install_python_packages():
    """Install Python dependencies"""
    print("Installing Python packages...")
    
    requirements = """
fastapi==0.104.1
uvicorn[standard]==0.24.0
websockets==12.0
aiohttp==3.9.1
pyserial==3.5
pyserial-asyncio==0.6
opencv-python==4.8.1
paddleocr==2.7.0
paddlepaddle==2.5.2
python-escpos==3.0
Pillow==10.1.0
pydantic==2.5.0
pydantic-settings==2.1.0
python-multipart==0.0.6
PyYAML==6.0.1
pandas==2.1.3
matplotlib==3.8.2
psutil==5.9.6
prometheus-client==0.19.0
PyJWT==2.8.0
passlib[bcrypt]==1.7.4
python-jose[cryptography]==3.3.0
requests==2.31.0
aiosqlite==0.19.0
httpx==0.25.2
"""
    
    with open('requirements.txt', 'w') as f:
        f.write(requirements)
    
    subprocess.run([
        sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
    ])
    
    print("✓ Python packages installed")

def initialize_database():
    """Initialize database with schema"""
    import sqlite3
    
    conn = sqlite3.connect('data/local.db')
    cursor = conn.cursor()
    
    # Create tables
    cursor.executescript("""
        -- Weighing records
        CREATE TABLE IF NOT EXISTS weighing_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            record_uuid TEXT UNIQUE NOT NULL,
            license_plate TEXT NOT NULL,
            farmer_id INTEGER,
            farmer_name TEXT,
            first_weight REAL,
            second_weight REAL,
            net_weight REAL,
            first_weight_time DATETIME,
            second_weight_time DATETIME,
            first_weight_image TEXT,
            second_weight_image TEXT,
            operator_id INTEGER,
            status TEXT DEFAULT 'pending',
            sync_status TEXT DEFAULT 'not_synced',
            sync_attempts INTEGER DEFAULT 0,
            last_sync_attempt DATETIME,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            synced_at DATETIME
        );
        
        -- Farmers
        CREATE TABLE IF NOT EXISTS farmers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE,
            name TEXT NOT NULL,
            phone TEXT,
            line_id TEXT,
            address TEXT,
            active BOOLEAN DEFAULT 1,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            sync_timestamp DATETIME
        );
        
        -- Users
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            full_name TEXT NOT NULL,
            role TEXT NOT NULL,
            shift TEXT,
            active BOOLEAN DEFAULT 1,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            last_login DATETIME
        );
        
        -- System logs
        CREATE TABLE IF NOT EXISTS system_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            log_level TEXT NOT NULL,
            component TEXT NOT NULL,
            message TEXT NOT NULL,
            details TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        );
        
        -- Create indexes
        CREATE INDEX IF NOT EXISTS idx_weighing_created ON weighing_records(created_at);
        CREATE INDEX IF NOT EXISTS idx_weighing_sync ON weighing_records(sync_status);
        CREATE INDEX IF NOT EXISTS idx_weighing_farmer ON weighing_records(farmer_id);
        CREATE INDEX IF NOT EXISTS idx_farmers_code ON farmers(code);
    """)
    
    # Create default admin user
    import hashlib
    import secrets
    
    salt = secrets.token_hex(16)
    password = "admin123"  # Default password
    pwd_hash = hashlib.sha256((password + salt).encode()).hexdigest()
    password_hash = f"{salt}${pwd_hash}"
    
    cursor.execute("""
        INSERT OR IGNORE INTO users (username, password_hash, full_name, role)
        VALUES (?, ?, ?, ?)
    """, ('admin', password_hash, 'Administrator', 'admin'))
    
    conn.commit()
    conn.close()
    
    print("✓ Database initialized")
    print("  Default admin credentials: username=admin, password=admin123")
    print("  IMPORTANT: Change the default password after first login!")

def create_windows_service():
    """Create Windows service configuration"""
    service_script = """
import win32serviceutil
import win32service
import win32event
import servicemanager
import socket
import sys
import subprocess

class SugarcaneWeighbridgeService(win32serviceutil.ServiceFramework):
    _svc_name_ = "SugarcaneWeighbridge"
    _svc_display_name_ = "Sugarcane Weighbridge System"
    _svc_description_ = "Smart Sugarcane Weighbridge Management System"
    
    def __init__(self, args):
        win32serviceutil.ServiceFramework.__init__(self, args)
        self.stop_event = win32event.CreateEvent(None, 0, 0, None)
        self.process = None
        
    def SvcStop(self):
        self.ReportServiceStatus(win32service.SERVICE_STOP_PENDING)
        win32event.SetEvent(self.stop_event)
        if self.process:
            self.process.terminate()
            
    def SvcDoRun(self):
        servicemanager.LogMsg(
            servicemanager.EVENTLOG_INFORMATION_TYPE,
            servicemanager.PYS_SERVICE_STARTED,
            (self._svc_name_, '')
        )
        self.main()
        
    def main(self):
        # Start the application
        self.process = subprocess.Popen([
            sys.executable,
            "main.py"
        ])
        
        # Wait for stop signal
        win32event.WaitForSingleObject(self.stop_event, win32event.INFINITE)

if __name__ == '__main__':
    if len(sys.argv) == 1:
        servicemanager.Initialize()
        servicemanager.PrepareToHostSingle(SugarcaneWeighbridgeService)
        servicemanager.StartServiceCtrlDispatcher()
    else:
        win32serviceutil.HandleCommandLine(SugarcaneWeighbridgeService)
"""
    
    with open('windows_service.py', 'w') as f:
        f.write(service_script)
    
    print("✓ Windows service script created")
    print("  To install as service: python windows_service.py install")
    print("  To start service: python windows_service.py start")

def create_systemd_service():
    """Create systemd service for Linux"""
    service_config = """[Unit]
Description=Sugarcane Weighbridge System
After=network.target

[Service]
Type=simple
User=weighbridge
WorkingDirectory=/opt/sugarcane-weighbridge
ExecStart=/usr/bin/python3 main.py
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
"""
    
    with open('sugarcane-weighbridge.service', 'w') as f:
        f.write(service_config)
    
    print("✓ Systemd service file created")
    print("  To install: sudo cp sugarcane-weighbridge.service /etc/systemd/system/")
    print("  To enable: sudo systemctl enable sugarcane-weighbridge")
    print("  To start: sudo systemctl start sugarcane-weighbridge")

def create_startup_script():
    """Create startup script"""
    if platform.system() == "Windows":
        script_content = """@echo off
echo Starting Sugarcane Weighbridge System...
cd /d %~dp0
python main.py
pause
"""
        with open('start.bat', 'w') as f:
            f.write(script_content)
        print("✓ Created start.bat")
        
    else:
        script_content = """#!/bin/bash
echo "Starting Sugarcane Weighbridge System..."
cd "$(dirname "$0")"
python3 main.py
"""
        with open('start.sh', 'w') as f:
            f.write(script_content)
        os.chmod('start.sh', 0o755)
        print("✓ Created start.sh")

def main():
    print("=" * 60)
    print("Sugarcane Weighbridge System Installation")
    print("=" * 60)
    print()
    
    check_python_version()
    install_system_dependencies()
    create_directory_structure()
    install_python_packages()
    initialize_database()
    
    if platform.system() == "Windows":
        create_windows_service()
    else:
        create_systemd_service()
    
    create_startup_script()
    
    print()
    print("=" * 60)
    print("Installation completed successfully!")
    print("=" * 60)
    print()
    print("Next steps:")
    print("1. Review and update config/settings.yaml")
    print("2. Configure hardware connections (serial port, camera, ESP32)")
    print("3. Test hardware connections: python test_hardware.py")
    print("4. Start the system: python main.py (or use start script)")
    print("5. Access web interface: http://localhost:8000")
    print()
    print("For production deployment:")
    print("- Install as system service")
    print("- Configure firewall rules")
    print("- Set up SSL/TLS certificates")
    print("- Configure automated backups")
    print()

if __name__ == '__main__':
    main()