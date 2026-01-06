# config/config_manager.py
import yaml
import json
from typing import Any, Dict
from pathlib import Path

class ConfigurationManager:
    def __init__(self, config_file='config/settings.yaml'):
        self.config_file = config_file
        self.config = {}
        self.load_configuration()
    
    def load_configuration(self):
        """Load configuration from YAML file"""
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                self.config = yaml.safe_load(f)
        except FileNotFoundError:
            self.create_default_configuration()
            self.load_configuration()
    
    def create_default_configuration(self):
        """Create default configuration file"""
        default_config = {
            'system': {
                'site_name': 'ลานชั่งอ้อย',
                'site_code': 'SC001',
                'timezone': 'Asia/Bangkok',
                'language': 'th',
                'auto_backup': True,
                'backup_interval_hours': 4
            },
            'hardware': {
                'serial_port': {
                    'port': 'COM1',  # Windows default, change to /dev/tty.* for macOS/Linux
                    'baudrate': 9600,
                    'timeout': 1,
                    'retry_attempts': 3,
                    'auto_detect': True  # Try to auto-detect port if not found
                },
                'camera': {
                    'device_index': 0,
                    'resolution_width': 1280,
                    'resolution_height': 720,
                    'fps': 30,
                    'ocr_confidence_threshold': 0.7
                },
                'esp32': {
                    'ip_address': '192.168.1.100',
                    'port': 80,
                    'timeout_seconds': 5,
                    'retry_attempts': 3
                },
                'printer': {
                    'vendor_id': '0x04b8',
                    'product_id': '0x0e15',
                    'paper_width': 80,  # mm
                    'auto_cut': True
                }
            },
            'weighing': {
                'min_truck_weight_kg': 500,
                'max_truck_weight_kg': 50000,
                'stability_threshold_kg': 10,
                'stability_duration_seconds': 3,
                'auto_tare': False,
                'require_plate_confirmation': True,
                'allow_manual_plate_entry': True,
                'barrier_open_duration_seconds': 10
            },
            'database': {
                'local_db_path': 'data/local.db',
                'backup_path': 'backups/',
                'retention_days': 30,
                'wal_mode': True
            },
            'sync': {
                'enabled': True,
                'cloud_api_url': 'https://api.sugarcane.example.com',
                'sync_interval_seconds': 30,
                'batch_size': 50,
                'max_retry_attempts': 5,
                'retry_delay_seconds': 60
            },
            'notifications': {
                'line': {
                    'enabled': True,
                    'notify_token': '',
                    'send_on_first_weigh': True,
                    'send_on_complete': True
                },
                'email': {
                    'enabled': False,
                    'smtp_server': 'smtp.gmail.com',
                    'smtp_port': 587,
                    'admin_email': 'admin@example.com'
                }
            },
            'security': {
                'require_authentication': True,
                'session_timeout_hours': 8,
                'password_min_length': 6,
                'max_login_attempts': 5,
                'lockout_duration_minutes': 15
            },
            'monitoring': {
                'health_check_interval_seconds': 30,
                'metrics_export_enabled': True,
                'metrics_port': 9090,
                'alert_on_component_failure': True,
                'alert_threshold_failures': 3
            },
            'ui': {
                'theme': 'dark',
                'font_size': 'medium',
                'show_camera_feed': True,
                'auto_refresh_interval_seconds': 1,
                'confirm_timeout_seconds': 30
            }
        }
        
        Path('config').mkdir(exist_ok=True)
        with open(self.config_file, 'w', encoding='utf-8') as f:
            yaml.dump(default_config, f, allow_unicode=True, default_flow_style=False)
    
    def get(self, key_path: str, default: Any = None) -> Any:
        """Get configuration value using dot notation
        Example: config.get('hardware.serial_port.port')
        """
        keys = key_path.split('.')
        value = self.config
        
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        
        return value
    
    def set(self, key_path: str, value: Any):
        """Set configuration value and save"""
        keys = key_path.split('.')
        config = self.config
        
        for key in keys[:-1]:
            if key not in config:
                config[key] = {}
            config = config[key]
        
        config[keys[-1]] = value
        self.save_configuration()
    
    def save_configuration(self):
        """Save configuration to file"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            yaml.dump(self.config, f, allow_unicode=True, default_flow_style=False)
    
    def validate_configuration(self) -> list:
        """Validate configuration and return errors"""
        errors = []
        
        # Validate serial port
        serial_port = self.get('hardware.serial_port.port')
        if not serial_port:
            errors.append("Serial port not configured")
        
        # Validate ESP32 IP
        esp32_ip = self.get('hardware.esp32.ip_address')
        if not self.is_valid_ip(esp32_ip):
            errors.append(f"Invalid ESP32 IP address: {esp32_ip}")
        
        # Validate weighing thresholds
        min_weight = self.get('weighing.min_truck_weight_kg')
        max_weight = self.get('weighing.max_truck_weight_kg')
        if min_weight >= max_weight:
            errors.append("Min truck weight must be less than max weight")
        
        # Validate cloud API URL
        if self.get('sync.enabled'):
            api_url = self.get('sync.cloud_api_url')
            if not api_url or not api_url.startswith('http'):
                errors.append("Invalid cloud API URL")
        
        return errors
    
    @staticmethod
    def is_valid_ip(ip: str) -> bool:
        """Validate IP address format"""
        try:
            parts = ip.split('.')
            return len(parts) == 4 and all(0 <= int(part) <= 255 for part in parts)
        except:
            return False