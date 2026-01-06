# core/recovery_manager.py
import asyncio
from datetime import datetime, timedelta
from typing import Callable, Dict

class AutoRecoveryManager:
    def __init__(self, hardware_controllers):
        self.controllers = hardware_controllers
        self.recovery_strategies = {
            'serial_port': self.recover_serial_connection,
            'camera': self.recover_camera,
            'esp32_relay': self.recover_esp32,
            'printer': self.recover_printer,
            'database': self.recover_database
        }
        self.recovery_attempts = {}
        self.max_recovery_attempts = 5
        self.recovery_cooldown = timedelta(minutes=5)
        
    async def attempt_recovery(self, component: str) -> bool:
        """Attempt to recover a failed component"""
        
        if component not in self.recovery_strategies:
            logging.error(f"No recovery strategy for {component}")
            return False
        
        attempt_key = f"{component}_{datetime.now().date()}"
        attempts = self.recovery_attempts.get(attempt_key, 0)
        
        if attempts >= self.max_recovery_attempts:
            logging.error(
                f"Max recovery attempts reached for {component}. "
                f"Manual intervention required."
            )
            await self.notify_administrator(component)
            return False
        
        self.recovery_attempts[attempt_key] = attempts + 1
        
        logging.info(f"Attempting recovery for {component} (attempt {attempts + 1})")
        
        try:
            recovery_func = self.recovery_strategies[component]
            success = await recovery_func()
            
            if success:
                logging.info(f"Successfully recovered {component}")
                self.recovery_attempts[attempt_key] = 0
                return True
            else:
                logging.warning(f"Recovery failed for {component}")
                return False
                
        except Exception as e:
            logging.error(f"Recovery exception for {component}: {e}")
            return False
    
    async def recover_serial_connection(self) -> bool:
        """Attempt to reconnect to serial port"""
        try:
            # Close existing connection if any
            if self.controllers['weight'].serial_conn:
                self.controllers['weight'].serial_conn.close()
            
            await asyncio.sleep(2)
            
            # Attempt reconnection
            await self.controllers['weight'].connect()
            
            # Verify connection with test read
            test_weight = await asyncio.wait_for(
                self.controllers['weight'].read_weight_once(),
                timeout=5
            )
            
            return test_weight is not None
            
        except Exception as e:
            logging.error(f"Serial recovery failed: {e}")
            return False
    
    async def recover_camera(self) -> bool:
        """Attempt to reinitialize camera"""
        try:
            # Release existing camera
            if self.controllers['camera'].cap:
                self.controllers['camera'].cap.release()
            
            await asyncio.sleep(2)
            
            # Reinitialize
            await self.controllers['camera'].initialize()
            
            # Test capture
            test_result = await self.controllers['camera'].capture_and_recognize()
            
            return test_result is not None
            
        except Exception as e:
            logging.error(f"Camera recovery failed: {e}")
            return False
    
    async def recover_esp32(self) -> bool:
        """Attempt to reconnect to ESP32"""
        try:
            # Test connection
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    f"http://{self.controllers['gpio'].esp32_ip}/health",
                    timeout=aiohttp.ClientTimeout(total=5)
                ) as response:
                    return response.status == 200
                    
        except Exception as e:
            logging.error(f"ESP32 recovery failed: {e}")
            
            # If ESP32 is unresponsive, could be power issue
            # Implement power cycle through relay if available
            await self.attempt_esp32_power_cycle()
            return False
    
    async def recover_printer(self) -> bool:
        """Attempt to verify printer connectivity"""
        try:
            import subprocess
            # Check printer status using lpstat
            result = subprocess.run(['lpstat', '-p', 'epson'], capture_output=True, text=True, timeout=5)
            if 'idle' in result.stdout.lower() or 'is enabled' in result.stdout.lower():
                logging.info("Printer is available")
                return True
            else:
                logging.warning(f"Printer status: {result.stdout}")
                return False
            
        except Exception as e:
            logging.error(f"Printer recovery failed: {e}")
            return False
    
    async def recover_database(self) -> bool:
        """Attempt to recover database connection"""
        try:
            import sqlite3
            import shutil
            from datetime import datetime
            
            db_path = 'data/local.db'
            
            # Try simple reconnection first
            conn = sqlite3.connect(db_path)
            conn.execute("SELECT 1")
            conn.close()
            return True
            
        except sqlite3.DatabaseError as e:
            logging.error(f"Database corrupted: {e}")
            
            # Backup corrupted database
            backup_path = f'data/corrupted_{datetime.now():%Y%m%d_%H%M%S}.db'
            shutil.copy(db_path, backup_path)
            
            # Restore from last good backup
            await self.restore_database_from_backup()
            
            return True
        
        except Exception as e:
            logging.error(f"Database recovery failed: {e}")
            return False
    
    async def notify_administrator(self, component: str):
        """Send alert to administrator when recovery fails"""
        alert_message = f"""
        🚨 CRITICAL ALERT 🚨
        
        Component: {component}
        Status: Recovery Failed
        Max Attempts: {self.max_recovery_attempts}
        Time: {datetime.now()}
        
        Manual intervention required.
        System may be operating in degraded mode.
        """
        
        # Send via multiple channels
        await self.send_line_alert(alert_message)
        await self.send_email_alert(component, alert_message)
        await self.log_critical_alert(component)