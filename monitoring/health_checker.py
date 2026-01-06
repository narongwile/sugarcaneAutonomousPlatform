# monitoring/health_checker.py
"""
System Health Monitor - Weighbridge System
ตรวจสอบสถานะ: Serial Port, Printer, Database, System Resources
(Camera/OCR DISABLED)
"""
import asyncio
import psutil
import logging
from datetime import datetime
from typing import Dict

logger = logging.getLogger(__name__)


class SystemHealthMonitor:
    """Monitor system health for weighbridge components"""
    
    def __init__(self):
        self.health_status = {
            'serial_port': False,
            'printer': False,
            'database': False,
            'internet': False
        }
        self.last_check_time = {}
        self.alert_callbacks = []
        self.failure_counts = {}
        
    async def continuous_monitoring(self):
        """Run continuous health checks every 30 seconds"""
        logger.info("🏥 Starting health monitoring...")
        while True:
            try:
                await self.check_all_components()
                await self.check_system_resources()
            except Exception as e:
                logger.error(f"Health monitoring error: {e}")
            await asyncio.sleep(30)
    
    async def check_all_components(self):
        """Check health of all system components"""
        checks = [
            ('serial_port', self.check_serial_connection()),
            ('printer', self.check_printer_status()),
            ('database', self.check_database_connection()),
            ('internet', self.check_internet_connection())
        ]
        
        for component_name, check_coroutine in checks:
            try:
                is_healthy = await check_coroutine
                previous_status = self.health_status.get(component_name, False)
                self.health_status[component_name] = is_healthy
                
                if not is_healthy:
                    self.failure_counts[component_name] = \
                        self.failure_counts.get(component_name, 0) + 1
                    
                    if self.failure_counts[component_name] >= 3:
                        await self.trigger_alert(
                            component_name, 
                            'critical',
                            f'{component_name} has failed 3 consecutive checks'
                        )
                else:
                    self.failure_counts[component_name] = 0
                    
                if previous_status and not is_healthy:
                    await self.trigger_alert(
                        component_name,
                        'warning',
                        f'{component_name} status changed from healthy to unhealthy'
                    )
                    
            except Exception as e:
                logger.error(f"Health check failed for {component_name}: {e}")
    
    async def check_serial_connection(self) -> bool:
        """Verify serial port is responding"""
        try:
            import serial
            import glob
            
            # Check all possible USB ports
            usb_ports = glob.glob('/dev/ttyUSB*')
            for port in usb_ports:
                try:
                    test_port = serial.Serial(port, baudrate=2400, timeout=0.5)
                    test_port.close()
                    return True
                except:
                    continue
            return False
        except:
            return False
    
    async def check_printer_status(self) -> bool:
        """Check if printer is ready using lpstat"""
        try:
            import subprocess
            result = subprocess.run(
                ['lpstat', '-p', 'epson'], 
                capture_output=True, 
                text=True, 
                timeout=5
            )
            return 'idle' in result.stdout.lower() or 'enabled' in result.stdout.lower()
        except:
            return False
    
    async def check_database_connection(self) -> bool:
        """Verify database is accessible"""
        try:
            import sqlite3
            conn = sqlite3.connect('data/local.db', timeout=5)
            cursor = conn.cursor()
            cursor.execute("SELECT 1")
            conn.close()
            return True
        except:
            return False
    
    async def check_internet_connection(self) -> bool:
        """Test internet connectivity"""
        try:
            import socket
            socket.setdefaulttimeout(3)
            socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect(("8.8.8.8", 53))
            return True
        except:
            return False
    
    async def check_system_resources(self) -> Dict:
        """Monitor CPU, Memory, Disk usage"""
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            alerts = []
            
            if cpu_percent > 85:
                alerts.append(('cpu', f'High CPU usage: {cpu_percent}%'))
            
            if memory.percent > 90:
                alerts.append(('memory', f'High memory usage: {memory.percent}%'))
            
            if disk.percent > 90:
                alerts.append(('disk', f'Low disk space: {disk.percent}% used'))
            
            for resource, message in alerts:
                await self.trigger_alert(resource, 'warning', message)
            
            return {
                'cpu_percent': cpu_percent,
                'memory_percent': memory.percent,
                'disk_percent': disk.percent,
                'disk_free_gb': round(disk.free / (1024**3), 2)
            }
        except Exception as e:
            logger.error(f"Resource check error: {e}")
            return {}
    
    async def trigger_alert(self, component: str, severity: str, message: str):
        """Trigger alerts through registered callbacks"""
        alert_data = {
            'component': component,
            'severity': severity,
            'message': message,
            'timestamp': datetime.now().isoformat()
        }
        
        logger.warning(f"🚨 Alert [{severity}] {component}: {message}")
        
        for callback in self.alert_callbacks:
            try:
                await callback(alert_data)
            except Exception as e:
                logger.error(f"Alert callback failed: {e}")
    
    def get_health_report(self) -> Dict:
        """Generate comprehensive health report"""
        return {
            'timestamp': datetime.now().isoformat(),
            'overall_status': all(self.health_status.values()),
            'components': self.health_status.copy(),
            'failure_counts': self.failure_counts.copy()
        }


# Global instance
health_monitor = SystemHealthMonitor()