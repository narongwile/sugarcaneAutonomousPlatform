# core/websocket_manager.py
"""
WebSocket Manager - จัดการเฉพาะเครื่องชั่งน้ำหนัก
รองรับ: สถานะการเชื่อมต่อ และ ค่าน้ำหนักแบบ real-time
"""
from fastapi import WebSocket, WebSocketDisconnect
from typing import List, Dict, Any
import asyncio
import logging
from datetime import datetime
from enum import Enum


class MessageType(Enum):
    """WebSocket message types - เฉพาะที่เกี่ยวกับเครื่องชั่ง"""
    WEIGHT_UPDATE = "weight_update"      # อัพเดทค่าน้ำหนัก
    SCALE_STATUS = "scale_status"        # สถานะการเชื่อมต่อเครื่องชั่ง
    WEIGH_IN_SUCCESS = "weigh_in_success"   # ชั่งเข้าสำเร็จ
    WEIGH_OUT_SUCCESS = "weigh_out_success" # ชั่งออกสำเร็จ
    SYSTEM_STATUS = "system_status"      # สถานะระบบ
    ERROR = "error"                       # ข้อผิดพลาด
    PING = "ping"
    PONG = "pong"


class ConnectionManager:
    """
    WebSocket Connection Manager
    จัดการการเชื่อมต่อและส่งข้อมูลน้ำหนักแบบ real-time
    """
    
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.connection_metadata: Dict[WebSocket, Dict[str, Any]] = {}
        self.heartbeat_interval = 30  # seconds
        
    async def connect(self, websocket: WebSocket, client_info: Dict[str, Any] = None):
        """Accept new WebSocket connection"""
        await websocket.accept()
        self.active_connections.append(websocket)
        self.connection_metadata[websocket] = {
            'connected_at': datetime.now(),
            'client_info': client_info or {},
            'last_pong': datetime.now()
        }
        logging.info(f"✅ WebSocket client connected. Total: {len(self.active_connections)}")
        
    async def disconnect(self, websocket: WebSocket):
        """Remove WebSocket connection"""
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        if websocket in self.connection_metadata:
            del self.connection_metadata[websocket]
        logging.info(f"❌ WebSocket client disconnected. Total: {len(self.active_connections)}")
        
    async def send_personal_message(self, message: Dict[str, Any], websocket: WebSocket):
        """Send message to specific client"""
        try:
            await websocket.send_json(message)
        except Exception as e:
            logging.error(f"Error sending message: {e}")
            await self.disconnect(websocket)
            
    async def broadcast(self, message: Dict[str, Any], exclude: WebSocket = None):
        """Broadcast message to all connected clients"""
        disconnected = []
        
        for connection in self.active_connections:
            if connection == exclude:
                continue
            try:
                await connection.send_json(message)
            except Exception as e:
                logging.error(f"Broadcast error: {e}")
                disconnected.append(connection)
        
        # Clean up disconnected clients
        for conn in disconnected:
            await self.disconnect(conn)

    # ===== Weight Scale Methods =====
    
    async def send_weight_update(self, weight: float, stable: bool):
        """ส่งค่าน้ำหนักไปยังทุก clients"""
        message = {
            'type': MessageType.WEIGHT_UPDATE.value,
            'weight': weight,
            'stable': stable,
            'timestamp': datetime.now().isoformat()
        }
        await self.broadcast(message)
    
    async def send_scale_status(self, connected: bool, port: str = None, error: str = None):
        """ส่งสถานะการเชื่อมต่อเครื่องชั่ง"""
        message = {
            'type': MessageType.SCALE_STATUS.value,
            'connected': connected,
            'port': port,
            'error': error,
            'timestamp': datetime.now().isoformat()
        }
        await self.broadcast(message)
        
    async def send_error(self, error: str, error_code: str = None):
        """ส่ง error message"""
        message = {
            'type': MessageType.ERROR.value,
            'error': error,
            'error_code': error_code,
            'timestamp': datetime.now().isoformat()
        }
        await self.broadcast(message)

    # ===== Client Message Handler =====
        
    async def handle_client_message(self, websocket: WebSocket, message: Dict[str, Any]):
        """Handle incoming message from client"""
        message_type = message.get('type')
        action = message.get('action')
        
        # Handle ping/pong for connection keepalive
        if message_type == MessageType.PING.value:
            await self.send_personal_message({
                'type': MessageType.PONG.value,
                'timestamp': datetime.now().isoformat()
            }, websocket)
            if websocket in self.connection_metadata:
                self.connection_metadata[websocket]['last_pong'] = datetime.now()
            return
        
        # Handle weigh_in action (ชั่งเข้า)
        if action == 'weigh_in':
            await self._handle_weigh_in(message)
            return
        
        # Handle weigh_out action (ชั่งออก)
        if action == 'weigh_out':
            await self._handle_weigh_out(message)
            return
        
        logging.warning(f"Unknown message: {message_type or action}")
    
    async def _handle_weigh_in(self, message: Dict[str, Any]):
        """จัดการการชั่งเข้า"""
        plate = message.get('plate', '')
        logging.info(f"⬇️ Weigh-in request: {plate}")
        
        try:
            # Get current weight from hardware
            import main
            current_weight = 0.0
            
            if hasattr(main, 'hardware_controllers') and main.hardware_controllers:
                weight_reader = main.hardware_controllers.get('weight')
                if weight_reader and hasattr(weight_reader, 'get_weight'):
                    weight_data = await weight_reader.get_weight()
                    if weight_data and 'weight' in weight_data:
                        current_weight = weight_data['weight']
            
            # Fallback to weight from frontend
            if current_weight == 0.0:
                current_weight = message.get('weight', 0.0)
            
            # Save to database
            from config.config_manager import ConfigurationManager
            import sqlite3
            import uuid
            
            config = ConfigurationManager()
            db_path = config.get('database.local_db_path', 'data/local.db')
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            
            try:
                # Generate ticket number: YYYYMMDD + sequence
                today = datetime.now().strftime('%Y%m%d')
                
                cursor = conn.execute("SELECT value FROM settings WHERE key = 'last_ticket_date'")
                date_row = cursor.fetchone()
                last_date = date_row['value'] if date_row else ''
                
                cursor = conn.execute("SELECT value FROM settings WHERE key = 'last_ticket_seq'")
                seq_row = cursor.fetchone()
                last_seq = int(seq_row['value']) if seq_row else 0
                
                # Reset sequence if new day
                if last_date != today:
                    last_seq = 0
                
                new_seq = last_seq + 1
                ticket_no = f"{today}{str(new_seq).zfill(3)}"
                
                # Update settings
                conn.execute("INSERT OR REPLACE INTO settings (key, value, updated_at) VALUES ('last_ticket_date', ?, datetime('now', 'localtime'))", (today,))
                conn.execute("INSERT OR REPLACE INTO settings (key, value, updated_at) VALUES ('last_ticket_seq', ?, datetime('now', 'localtime'))", (str(new_seq),))
                
                # Insert weighing record
                farmer_id = message.get('farmer_id')
                farmer_name = message.get('farmer_name')
                record_uuid = str(uuid.uuid4())
                
                conn.execute("""
                    INSERT INTO weighing_records (
                        record_uuid, ticket_no, license_plate, farmer_id, farmer_name,
                        first_weight, first_weight_time, status
                    ) VALUES (?, ?, ?, ?, ?, ?, datetime('now', 'localtime'), 'weighing')
                """, (record_uuid, ticket_no, plate, farmer_id, farmer_name, current_weight))
                conn.commit()
                
                # Broadcast success
                await self.broadcast({
                    'type': MessageType.WEIGH_IN_SUCCESS.value,
                    'ticket_no': ticket_no,
                    'plate': plate,
                    'first_weight': current_weight,
                    'timestamp': datetime.now().isoformat()
                })
                
                logging.info(f"✅ Weigh-in success: Ticket={ticket_no}, Weight={current_weight}kg")
                
            finally:
                conn.close()
                
        except Exception as e:
            logging.error(f"Weigh-in error: {e}")
            await self.send_error(f"ชั่งเข้าไม่สำเร็จ: {str(e)}")
    
    async def _handle_weigh_out(self, message: Dict[str, Any]):
        """จัดการการชั่งออก"""
        plate = message.get('plate', '')
        ticket_no = message.get('ticket_no', '')
        logging.info(f"⬆️ Weigh-out request: plate={plate}, ticket={ticket_no}")
        
        try:
            # Get current weight from hardware
            import main
            current_weight = 0.0
            
            if hasattr(main, 'hardware_controllers') and main.hardware_controllers:
                weight_reader = main.hardware_controllers.get('weight')
                if weight_reader and hasattr(weight_reader, 'get_weight'):
                    weight_data = await weight_reader.get_weight()
                    if weight_data and 'weight' in weight_data:
                        current_weight = weight_data['weight']
            
            if current_weight == 0.0:
                current_weight = message.get('weight', 0.0)
            
            # Update database
            from config.config_manager import ConfigurationManager
            import sqlite3
            
            config = ConfigurationManager()
            db_path = config.get('database.local_db_path', 'data/local.db')
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            
            try:
                # Find pending record
                if ticket_no:
                    cursor = conn.execute("""
                        SELECT id, ticket_no, first_weight, farmer_name FROM weighing_records 
                        WHERE ticket_no = ? AND status = 'weighing'
                    """, (ticket_no,))
                else:
                    cursor = conn.execute("""
                        SELECT id, ticket_no, first_weight, farmer_name FROM weighing_records 
                        WHERE license_plate = ? AND status = 'weighing'
                        ORDER BY created_at DESC LIMIT 1
                    """, (plate,))
                
                record = cursor.fetchone()
                
                if not record:
                    await self.send_error("ไม่พบรายการชั่งเข้า กรุณาชั่งเข้าก่อน")
                    return
                
                first_weight = record['first_weight']
                net_weight = abs(first_weight - current_weight)
                found_ticket = record['ticket_no']
                record_id = record['id']
                farmer_name = record['farmer_name'] or 'เกษตรกรทั่วไป'
                
                # Update record
                conn.execute("""
                    UPDATE weighing_records 
                    SET second_weight = ?, net_weight = ?, 
                        second_weight_time = datetime('now', 'localtime'), status = 'completed'
                    WHERE id = ?
                """, (current_weight, net_weight, record_id))
                conn.commit()
                
                # Print receipt
                try:
                    await self._print_receipt(found_ticket, plate, farmer_name, 
                                             first_weight, current_weight, net_weight)
                except Exception as print_error:
                    logging.warning(f"Print error: {print_error}")
                
                # Broadcast success
                await self.broadcast({
                    'type': MessageType.WEIGH_OUT_SUCCESS.value,
                    'ticket_no': found_ticket,
                    'plate': plate,
                    'farmer_name': farmer_name,
                    'first_weight': first_weight,
                    'second_weight': current_weight,
                    'net_weight': net_weight,
                    'printed': True,
                    'timestamp': datetime.now().isoformat()
                })
                
                logging.info(f"✅ Weigh-out success: Ticket={found_ticket}, Net={net_weight}kg")
                
            finally:
                conn.close()
                
        except Exception as e:
            logging.error(f"Weigh-out error: {e}")
            await self.send_error(f"ชั่งออกไม่สำเร็จ: {str(e)}")

    async def _print_receipt(self, ticket_no, plate, farmer_name, first_weight, second_weight, net_weight):
        """พิมพ์ใบเสร็จ"""
        import asyncio
        loop = asyncio.get_event_loop()
        await loop.run_in_executor(None, self._print_receipt_sync, 
                                   ticket_no, plate, farmer_name, 
                                   first_weight, second_weight, net_weight)

    def _print_receipt_sync(self, ticket_no, plate, farmer_name, first_weight, second_weight, net_weight):
        """สร้างและพิมพ์ใบเสร็จ"""
        import os
        import subprocess
        from PIL import Image, ImageDraw, ImageFont
        
        try:
            PRINTER_NAME = "epson"
            IMG_WIDTH = 800
            
            # Directory for receipts
            script_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            ARCHIVE_DIR = os.path.join(script_dir, "data", "receipts")
            os.makedirs(ARCHIVE_DIR, exist_ok=True)
            
            now = datetime.now()
            
            # Create image
            image = Image.new('1', (IMG_WIDTH, 800), 1)
            draw = ImageDraw.Draw(image)
            
            # Load fonts
            font_path_bold = "/usr/share/fonts/truetype/tlwg/Garuda-Bold.ttf"
            font_path_regular = "/usr/share/fonts/truetype/tlwg/Garuda.ttf"
            
            try:
                font_title = ImageFont.truetype(font_path_bold, 48)
                font_header = ImageFont.truetype(font_path_bold, 32)
                font_body = ImageFont.truetype(font_path_regular, 26)
                font_small = ImageFont.truetype(font_path_regular, 22)
            except:
                font_title = font_header = font_body = font_small = ImageFont.load_default()
            
            # Helper function
            def draw_centered(y, text, font):
                bbox = draw.textbbox((0, 0), text, font=font)
                x = (IMG_WIDTH - (bbox[2] - bbox[0])) // 2
                draw.text((x, y), text, font=font, fill=0)
                return y + (bbox[3] - bbox[1]) + 5
            
            # Draw receipt
            y = 25
            y = draw_centered(y, "อิศราฟาร์ม", font_title)
            y = draw_centered(y, "ม.2 ต.หัวทะเล อ.บำเหน็จณรงค์ จ.ชัยภูมิ", font_small)
            y = draw_centered(y, "081-877-0280", font_body)
            y += 10
            y = draw_centered(y, "[ ใบชั่งรับซื้อสินค้า ]", font_header)
            y += 20
            
            # Info
            draw.text((40, y), f"เลขที่: {ticket_no}", font=font_body, fill=0)
            draw.text((420, y), f"วันที่: {now.strftime('%d/%m/%Y')}", font=font_body, fill=0)
            y += 35
            draw.text((40, y), f"ผู้ขาย: {farmer_name[:20]}", font=font_body, fill=0)
            draw.text((420, y), f"ทะเบียน: {plate}", font=font_body, fill=0)
            y += 50
            
            # Weight table
            draw.text((40, y), f"น้ำหนักเข้า: {first_weight:,.0f} kg", font=font_body, fill=0)
            y += 35
            draw.text((40, y), f"น้ำหนักออก: {second_weight:,.0f} kg", font=font_body, fill=0)
            y += 45
            draw.text((40, y), f"น้ำหนักสุทธิ: {net_weight:,.0f} kg", font=font_header, fill=0)
            y += 80
            
            # Signatures
            dots = "......................."
            draw.text((100, y), dots, font=font_body, fill=0)
            draw.text((500, y), dots, font=font_body, fill=0)
            y += 30
            draw.text((120, y), "ผู้ชั่ง", font=font_small, fill=0)
            draw.text((500, y), "ผู้ขับรถ", font=font_small, fill=0)
            y += 50
            
            # Crop and save
            cropped = image.crop((0, 0, IMG_WIDTH, y))
            filename = f"receipt_{ticket_no}_{now.strftime('%Y%m%d_%H%M%S')}.png"
            filepath = os.path.join(ARCHIVE_DIR, filename)
            cropped.save(filepath)
            
            # Print
            cmd = f"lp -d {PRINTER_NAME} -o media=A5 -o fit-to-page {filepath}"
            subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            logging.info(f"🖨️ Receipt printed: {filepath}")
            
        except Exception as e:
            logging.error(f"Print error: {e}")
            raise

    # ===== Heartbeat =====
    
    async def heartbeat_task(self):
        """Send periodic heartbeat to check connections"""
        while True:
            await asyncio.sleep(self.heartbeat_interval)
            
            now = datetime.now()
            stale = []
            
            for ws, metadata in self.connection_metadata.items():
                last_pong = metadata.get('last_pong', now)
                if (now - last_pong).total_seconds() > self.heartbeat_interval * 2:
                    stale.append(ws)
                else:
                    try:
                        await ws.send_json({
                            'type': MessageType.PING.value,
                            'timestamp': now.isoformat()
                        })
                    except:
                        stale.append(ws)
            
            for conn in stale:
                await self.disconnect(conn)
                
    def get_connection_count(self) -> int:
        """Get number of active connections"""
        return len(self.active_connections)


# Global instance
connection_manager = ConnectionManager()
