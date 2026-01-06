#!/usr/bin/env python3
"""
Weight Reader Server - Standalone WebSocket Server
อ่านค่าน้ำหนักจากเครื่องชั่งและ broadcast ผ่าน WebSocket

การใช้งาน:
    python3 weight_server.py

Port: 8001 (แยกจาก main server ที่รันบน 8000)
"""
import asyncio
import serial
import serial.tools.list_ports
import glob
import re
import json
import logging
from datetime import datetime
from typing import Optional, Set
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)

# ==========================================
# Configuration
# ==========================================
WEBSOCKET_PORT = 8001
SERIAL_BAUDRATE = 2400
SERIAL_TIMEOUT = 1


# ==========================================
# FastAPI App
# ==========================================
app = FastAPI(title="Weight Reader Server", version="1.0.0")

# CORS - allow all origins for WebSocket
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# WebSocket Manager
# ==========================================
class WeightWebSocketManager:
    """Manage WebSocket connections for weight broadcasting"""
    
    def __init__(self):
        self.connections: Set[WebSocket] = set()
        self.current_weight: float = 0.0
        self.is_stable: bool = False
        self.is_connected: bool = False
        self.port: str = ""
    
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.connections.add(websocket)
        logger.info(f"✅ Client connected. Total: {len(self.connections)}")
        
        # Send current status immediately
        await self.send_status(websocket)
        await self.send_weight(websocket)
    
    async def disconnect(self, websocket: WebSocket):
        self.connections.discard(websocket)
        logger.info(f"❌ Client disconnected. Total: {len(self.connections)}")
    
    async def send_weight(self, websocket: WebSocket = None):
        """Send weight to one or all clients"""
        message = {
            "type": "weight_update",
            "weight": self.current_weight,
            "stable": self.is_stable,
            "timestamp": datetime.now().isoformat()
        }
        
        if websocket:
            try:
                await websocket.send_json(message)
            except:
                pass
        else:
            await self.broadcast(message)
    
    async def send_status(self, websocket: WebSocket = None):
        """Send scale connection status"""
        message = {
            "type": "scale_status",
            "connected": self.is_connected,
            "port": self.port,
            "timestamp": datetime.now().isoformat()
        }
        
        if websocket:
            try:
                await websocket.send_json(message)
            except:
                pass
        else:
            await self.broadcast(message)
    
    async def broadcast(self, message: dict):
        """Broadcast to all connected clients"""
        disconnected = []
        for ws in self.connections:
            try:
                await ws.send_json(message)
            except:
                disconnected.append(ws)
        
        for ws in disconnected:
            self.connections.discard(ws)


# Global manager
ws_manager = WeightWebSocketManager()


# ==========================================
# Serial Weight Reader
# ==========================================
class SerialWeightReader:
    """Read weight from serial port"""
    
    def __init__(self, baudrate: int = SERIAL_BAUDRATE):
        self.baudrate = baudrate
        self.serial_conn: Optional[serial.Serial] = None
        self.port: str = ""
    
    def find_serial_port(self) -> Optional[str]:
        """Auto-detect USB serial port"""
        # Try /dev/ttyUSB*
        usb_ports = sorted(glob.glob('/dev/ttyUSB*'))
        
        # Also check pyserial detection
        for p in serial.tools.list_ports.comports():
            if p.device not in usb_ports:
                usb_ports.append(p.device)
        
        logger.info(f"🔍 Found ports: {usb_ports}")
        
        for port in usb_ports:
            try:
                test = serial.Serial(port, self.baudrate, timeout=0.5)
                test.close()
                return port
            except:
                continue
        
        return None
    
    async def connect(self) -> bool:
        """Connect to serial port"""
        port = self.find_serial_port()
        
        if not port:
            logger.error("❌ No serial port found")
            return False
        
        try:
            # Close existing connection if any
            if self.serial_conn:
                try:
                    self.serial_conn.close()
                except:
                    pass
            
            self.serial_conn = serial.Serial(
                port=port,
                baudrate=self.baudrate,
                bytesize=serial.EIGHTBITS,
                parity=serial.PARITY_NONE,
                stopbits=serial.STOPBITS_ONE,
                timeout=2,          # 2 second timeout for readline
                xonxoff=False,      # No software flow control
                rtscts=False,       # No hardware flow control
                dsrdtr=False        # No DSR/DTR
            )
            
            # Flush buffers
            self.serial_conn.reset_input_buffer()
            self.serial_conn.reset_output_buffer()
            
            self.port = port
            logger.info(f"✅ Connected to {port} @ {self.baudrate} baud")
            logger.info(f"   Settings: 8N1, timeout=2s, no flow control")
            return True
        except Exception as e:
            logger.error(f"❌ Connect failed: {e}")
            return False
    
    def parse_weight(self, raw_data: bytes) -> Optional[dict]:
        """Parse weight data from bytes
        
        Cardinal Scale format examples:
        - 00000. k g 0000.kg g g 00000 kg g
        - May contain \\x80 bytes (binary noise)
        """
        try:
            # Debug: log raw data periodically
            if hasattr(self, '_parse_count'):
                self._parse_count += 1
            else:
                self._parse_count = 0
            
            # Log raw hex every 20 reads
            if self._parse_count % 20 == 1:
                logger.info(f"📥 Raw ({len(raw_data)}b): {raw_data[:30].hex()}")
            
            # Filter non-ASCII bytes (remove \x80 etc)
            filtered = bytes([b for b in raw_data if 0x20 <= b <= 0x7E or b in (0x0A, 0x0D)])
            
            if len(filtered) < 2:
                return None
            
            data_str = filtered.decode('ascii', errors='ignore').strip()
            
            # Log filtered string periodically
            if self._parse_count % 20 == 1:
                logger.info(f"📝 Filtered: '{data_str}'")
            
            # Skip if empty or too short
            if not data_str or len(data_str) < 2:
                return None
            
            # Find weight number - look for digits
            # Pattern: 1-6 digits, optional dot, optional more digits
            match = re.search(r'(\d{1,6})\.?(\d*)', data_str)
            if not match:
                if self._parse_count % 50 == 1:
                    logger.warning(f"⚠️ No match in: '{data_str}'")
                return None
            
            # Build weight value
            integer_part = match.group(1).lstrip('0') or '0'
            decimal_part = match.group(2) if match.group(2) else ''
            
            if decimal_part:
                weight_str = f"{integer_part}.{decimal_part}"
            else:
                weight_str = integer_part
            
            weight = float(weight_str)
            
            # Check stable flag ('g' typically at end)
            is_stable = 'g' in data_str.lower()
            
            # Log successful parse periodically
            if self._parse_count % 30 == 1:
                logger.info(f"✅ Parsed: {weight} kg, stable={is_stable}")
            
            return {
                'weight': weight,
                'stable': is_stable
            }
            
        except Exception as e:
            if hasattr(self, '_parse_count') and self._parse_count % 100 == 1:
                logger.error(f"❌ Parse error: {e}")
            return None
    
    async def read_continuous(self):
        """Continuously read weight and broadcast"""
        import concurrent.futures
        import time
        
        executor = concurrent.futures.ThreadPoolExecutor(max_workers=1)
        last_reconnect = 0
        read_count = 0
        
        logger.info("📡 Starting continuous weight reading...")
        
        while True:
            try:
                # Auto-reconnect
                if not self.serial_conn or not self.serial_conn.is_open:
                    if time.time() - last_reconnect > 5:
                        logger.warning("🔄 Reconnecting...")
                        ws_manager.is_connected = False
                        await ws_manager.send_status()
                        
                        if await self.connect():
                            ws_manager.is_connected = True
                            ws_manager.port = self.port
                            await ws_manager.send_status()
                        
                        last_reconnect = time.time()
                    
                    await asyncio.sleep(1)
                    continue
                
                # Check for data
                bytes_waiting = 0
                try:
                    bytes_waiting = self.serial_conn.in_waiting
                except Exception as e:
                    logger.error(f"❌ in_waiting error: {e}")
                    self.serial_conn = None
                    continue
                
                # Debug: log bytes_waiting periodically
                read_count += 1
                if read_count % 100 == 1:
                    logger.info(f"🔍 Check #{read_count}: bytes_waiting={bytes_waiting}")
                
                if bytes_waiting > 0:
                    logger.info(f"📡 Data available: {bytes_waiting} bytes")
                    # Read in thread pool
                    loop = asyncio.get_event_loop()
                    try:
                        # Use read() instead of readline() - some scales don't send newline
                        def read_serial():
                            return self.serial_conn.read(bytes_waiting)
                        
                        raw_data = await asyncio.wait_for(
                            loop.run_in_executor(executor, read_serial),
                            timeout=2.0
                        )
                        logger.info(f"📥 Read {len(raw_data)} bytes: {raw_data[:30]}")
                    except asyncio.TimeoutError:
                        logger.warning("⏱️ Read timeout")
                        continue
                    except Exception as e:
                        logger.error(f"❌ Read error: {e}")
                        self.serial_conn = None
                        continue
                    
                    read_count += 1
                    result = self.parse_weight(raw_data)
                    
                    if result:
                        ws_manager.current_weight = result['weight']
                        ws_manager.is_stable = result['stable']
                        await ws_manager.broadcast({
                            "type": "weight_update",
                            "weight": result['weight'],
                            "stable": result['stable'],
                            "timestamp": datetime.now().isoformat()
                        })
                        
                        if read_count % 50 == 1:
                            logger.info(f"⚖️ Weight: {result['weight']} kg")
                
                await asyncio.sleep(0.1)
                
            except Exception as e:
                logger.error(f"Read error: {e}")
                await asyncio.sleep(1)


# Global reader
weight_reader = SerialWeightReader()


# ==========================================
# WebSocket Endpoint
# ==========================================
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await ws_manager.connect(websocket)
    try:
        while True:
            # Wait for messages (ping/pong)
            data = await websocket.receive_text()
            try:
                msg = json.loads(data)
                if msg.get('type') == 'ping':
                    await websocket.send_json({
                        "type": "pong",
                        "timestamp": datetime.now().isoformat()
                    })
            except:
                pass
    except WebSocketDisconnect:
        await ws_manager.disconnect(websocket)
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        await ws_manager.disconnect(websocket)


@app.get("/")
async def root():
    return {
        "service": "Weight Reader Server",
        "port": WEBSOCKET_PORT,
        "websocket": f"ws://localhost:{WEBSOCKET_PORT}/ws",
        "status": {
            "connected": ws_manager.is_connected,
            "port": ws_manager.port,
            "weight": ws_manager.current_weight,
            "stable": ws_manager.is_stable
        }
    }


@app.get("/status")
async def get_status():
    return {
        "connected": ws_manager.is_connected,
        "port": ws_manager.port,
        "weight": ws_manager.current_weight,
        "stable": ws_manager.is_stable,
        "clients": len(ws_manager.connections)
    }


# ==========================================
# Startup
# ==========================================
@app.on_event("startup")
async def startup():
    logger.info("🚀 Weight Reader Server starting...")
    
    # Connect to serial
    if await weight_reader.connect():
        ws_manager.is_connected = True
        ws_manager.port = weight_reader.port
    
    # Start reading in background
    asyncio.create_task(weight_reader.read_continuous())
    
    logger.info(f"✅ Server ready on port {WEBSOCKET_PORT}")


# ==========================================
# Main
# ==========================================
if __name__ == "__main__":
    print("=" * 50)
    print("  Weight Reader Server")
    print(f"  WebSocket: ws://0.0.0.0:{WEBSOCKET_PORT}/ws")
    print("=" * 50)
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=WEBSOCKET_PORT,
        log_level="info"
    )
