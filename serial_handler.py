# hardware/serial_handler.py
"""
Serial Handler for Weight Indicator
รองรับหลายแพลตฟอร์ม: Windows (COM), macOS/Linux (/dev/tty.*)
"""
import serial
import asyncio
import re
import logging
import platform
from typing import Optional
from datetime import datetime

logger = logging.getLogger(__name__)

class WeightIndicatorReader:
    """
    Weight Indicator Reader with cross-platform support
    - Windows: COM1, COM2, etc.
    - macOS: /dev/tty.usbserial-*, /dev/cu.usbserial-*
    - Linux: /dev/ttyUSB0, /dev/ttyACM0, etc.
    """
    def __init__(self, port=None, baudrate=2400):
        # Auto-detect port if not specified
        if port is None:
            port = self._get_default_port()
        
        self.port = port
        self.baudrate = baudrate
        self.serial_conn = None
        self.current_weight = 0.0
        self.is_stable = False
        self.callbacks = []
        
        logger.info(f"Initialized WeightIndicatorReader: port={port}, baudrate={baudrate}")
    
    def _get_default_port(self) -> str:
        """Get default serial port based on platform"""
        system = platform.system()
        
        if system == 'Windows':
            return 'COM1'
        elif system == 'Darwin':  # macOS
            # macOS uses /dev/tty.* or /dev/cu.*
            # Common patterns for USB serial adapters
            import glob
            possible_patterns = [
                '/dev/tty.usbserial-*',
                '/dev/tty.usbmodem*',
                '/dev/cu.usbserial-*',
                '/dev/cu.usbmodem*',
            ]
            
            for pattern in possible_patterns:
                ports = glob.glob(pattern)
                if ports:
                    logger.info(f"Found serial port: {ports[0]}")
                    return ports[0]
            
            # Return a common default (user should configure)
            return '/dev/tty.usbserial-0001'
        else:  # Linux
            return '/dev/ttyUSB0'
        
    async def connect(self):
        """Connect to serial port with auto-detection and reconnection"""
        import serial.tools.list_ports as list_ports
        import glob
        
        try:
            # Get all possible USB serial ports
            possible_ports = []
            
            # Add configured port first
            if self.port:
                possible_ports.append(self.port)
            
            # Linux: Add all /dev/ttyUSB* ports
            usb_ports = glob.glob('/dev/ttyUSB*')
            for p in sorted(usb_ports):
                if p not in possible_ports:
                    possible_ports.append(p)
            
            # Add ports from pyserial detection
            for p in list_ports.comports():
                if p.device not in possible_ports:
                    possible_ports.append(p.device)
            
            logger.info(f"🔍 Searching for weight scale in ports: {possible_ports}")
            
            # Try each port
            for port in possible_ports:
                try:
                    import os
                    if not os.path.exists(port):
                        continue
                    
                    logger.info(f"📡 Trying port: {port}")
                    
                    self.serial_conn = serial.Serial(
                        port=port,
                        baudrate=self.baudrate,
                        bytesize=serial.EIGHTBITS,
                        parity=serial.PARITY_NONE,
                        stopbits=serial.STOPBITS_ONE,
                        timeout=1,
                        write_timeout=1
                    )
                    
                    # Wait a moment then check if we can read data
                    import asyncio
                    await asyncio.sleep(0.5)
                    
                    if self.serial_conn.in_waiting > 0:
                        test_data = self.serial_conn.readline()
                        logger.info(f"📥 Test read from {port}: {test_data[:30]}")
                    
                    self.port = port
                    logger.info(f"✅ Weight scale connected on {self.port}")
                    return True
                    
                except serial.SerialException as e:
                    logger.warning(f"⚠️ Cannot use {port}: {e}")
                    if self.serial_conn:
                        try:
                            self.serial_conn.close()
                        except:
                            pass
                        self.serial_conn = None
                    continue
            
            # No ports found
            raise ValueError(f"❌ No weight scale found. Tried: {possible_ports}")
            
        except Exception as e:
            logger.error(f"Failed to connect weight indicator: {e}")
            raise
        
    async def read_weight_continuous(self):
        """Continuously read weight data from indicator - NON-BLOCKING with AUTO-RECONNECT"""
        import concurrent.futures
        import time
        
        read_count = 0
        last_success_time = time.time()
        reconnect_cooldown = 0
        executor = concurrent.futures.ThreadPoolExecutor(max_workers=1)
        
        logger.info("📡 Starting weight reading loop (non-blocking, auto-reconnect)")
        
        while True:
            try:
                # === AUTO-RECONNECT CHECK ===
                # If no serial connection or connection lost, try to reconnect
                if not self.serial_conn or not self.serial_conn.is_open:
                    if reconnect_cooldown <= 0:
                        logger.warning("🔄 Serial connection lost, attempting reconnect...")
                        try:
                            await self.connect()
                            logger.info("✅ Serial reconnected successfully")
                            reconnect_cooldown = 0
                            
                            # Notify UI of reconnection
                            from core.websocket_manager import connection_manager
                            await connection_manager.send_scale_status(
                                connected=True,
                                port=self.port
                            )
                        except Exception as e:
                            logger.error(f"❌ Reconnect failed: {e}")
                            reconnect_cooldown = 10  # Wait 10 seconds before retry
                            
                            # Notify UI of disconnection
                            from core.websocket_manager import connection_manager
                            await connection_manager.send_scale_status(
                                connected=False,
                                error=str(e)
                            )
                    else:
                        reconnect_cooldown -= 1
                        
                    await asyncio.sleep(1)
                    continue
                
                # === CHECK FOR DATA ===
                bytes_waiting = 0
                try:
                    bytes_waiting = self.serial_conn.in_waiting
                except (OSError, serial.SerialException) as e:
                    # Connection lost
                    logger.warning(f"⚠️ Serial error: {e}")
                    self.serial_conn = None
                    await asyncio.sleep(0.5)
                    continue
                
                if bytes_waiting > 0:
                    # Read in thread pool to avoid blocking
                    loop = asyncio.get_event_loop()
                    try:
                        raw_data = await asyncio.wait_for(
                            loop.run_in_executor(executor, self.serial_conn.readline),
                            timeout=2.0
                        )
                    except asyncio.TimeoutError:
                        logger.warning("⏱️ Serial read timeout")
                        await asyncio.sleep(0.5)
                        continue
                    except (OSError, serial.SerialException):
                        self.serial_conn = None
                        continue
                    
                    read_count += 1
                    last_success_time = time.time()
                    
                    # Debug log
                    if read_count % 50 == 1:
                        logger.info(f"📡 Serial active ({read_count} reads)")
                    
                    weight_data = self.parse_weight_data(raw_data)
                    
                    if weight_data:
                        self.current_weight = weight_data['weight']
                        self.is_stable = weight_data['stable']
                        
                        # Notify all registered callbacks
                        for callback in self.callbacks:
                            try:
                                await callback(weight_data)
                            except Exception as cb_error:
                                logger.error(f"Callback error: {cb_error}")
                else:
                    # No data - check if too long without data
                    if time.time() - last_success_time > 30:
                        logger.warning("⚠️ No data for 30 seconds, connection may be dead")
                        last_success_time = time.time()  # Reset to avoid spam
                
                # Yield control to event loop
                await asyncio.sleep(0.1)
                
            except Exception as e:
                logger.error(f"Serial loop error: {e}")
                await asyncio.sleep(1)
    
    def parse_weight_data(self, raw_data: bytes) -> Optional[dict]:
        """Parse weight indicator protocol
        Actual format from minicom: '00000. k g 0000.kg g g 00000 kg g'
        
        Format analysis:
        - 5-6 digits (weight)
        - '.' (decimal point)
        - 'k' or 'kg' (unit)
        - 'g' at end (stable indicator)
        
        Note: Raw data may contain \x80 bytes (binary noise) - must filter out
        """
        try:
            # STEP 1: Filter out non-ASCII bytes (like \x80)
            # Only keep bytes 0x20-0x7E (printable ASCII) and newlines
            filtered_bytes = bytes([b for b in raw_data if 0x20 <= b <= 0x7E or b in (0x0A, 0x0D)])
            
            if len(filtered_bytes) < 3:
                return None
            
            # Decode filtered data
            data_str = filtered_bytes.decode('ascii', errors='ignore')
            
            # Debug counter
            if hasattr(self, '_debug_counter'):
                self._debug_counter += 1
            else:
                self._debug_counter = 0
            
            # Log periodically
            if self._debug_counter % 30 == 1:
                logger.info(f"📊 Filtered: '{data_str.strip()}'")
            
            # STEP 2: Extract weight number
            # Pattern: digits followed by optional dot and more digits
            # Examples: "000090.", "1234", "00000"
            weight_match = re.search(r'(\d{1,6})\.?(\d*)', data_str)
            
            if not weight_match:
                return None
            
            # Build weight value
            integer_part = weight_match.group(1).lstrip('0') or '0'
            decimal_part = weight_match.group(2) if weight_match.group(2) else ''
            
            if decimal_part:
                weight_str = f"{integer_part}.{decimal_part}"
            else:
                weight_str = integer_part
            
            try:
                weight = float(weight_str)
            except ValueError:
                return None
            
            # STEP 3: Check stability flag
            # 'g' at end means stable, 'n' means not stable
            is_stable = 'g' in data_str.lower()
            
            # Log successful parse periodically
            if self._debug_counter % 50 == 1:
                logger.info(f"⚖️ Parsed: {weight} kg, Stable: {is_stable}")
            
            return {
                'weight': weight,
                'stable': is_stable,
                'unit': 'kg',
                'timestamp': datetime.now()
            }
                    
        except Exception as e:
            if hasattr(self, '_debug_counter') and self._debug_counter % 100 == 0:
                logger.error(f"Parse error: {e}")
        
        return None
    
    async def get_weight(self) -> Optional[dict]:
        """
        Get current weight reading - async compatible method
        สำหรับให้ websocket_manager เรียกใช้
        """
        return {
            'weight': self.current_weight,
            'stable': self.is_stable,
            'unit': 'kg',
            'timestamp': datetime.now()
        }
    
    def disconnect(self):
        """Close serial connection"""
        if self.serial_conn and self.serial_conn.is_open:
            try:
                self.serial_conn.close()
                logger.info(f"Disconnected from {self.port}")
            except Exception as e:
                logger.error(f"Error closing serial port: {e}")
    
    def __del__(self):
        """Cleanup on object destruction"""
        self.disconnect()