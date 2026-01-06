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
    PENDING_QUEUE_UPDATE = "pending_queue_update"  # อัพเดทรายการรอชั่งออก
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
    
    async def broadcast_pending_queue(self):
        """Broadcast pending queue to all clients for real-time updates"""
        try:
            import sqlite3
            from config.config_manager import ConfigurationManager
            
            config = ConfigurationManager()
            db_path = config.get('database.local_db_path', 'data/local.db')
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            
            cursor = conn.execute("""
                SELECT 
                    id, ticket_no, license_plate, farmer_name,
                    first_weight, 
                    strftime('%H:%M', first_weight_time) as weigh_in_time,
                    strftime('%d/%m/%Y', created_at) as date
                FROM weighing_records 
                WHERE status = 'weighing'
                ORDER BY created_at ASC
            """)
            rows = cursor.fetchall()
            conn.close()
            
            records = []
            for row in rows:
                records.append({
                    "id": row["id"],
                    "ticket_no": row["ticket_no"],
                    "license_plate": row["license_plate"],
                    "farmer_name": row["farmer_name"] or "ไม่ระบุ",
                    "first_weight": row["first_weight"],
                    "weigh_in_time": row["weigh_in_time"],
                    "date": row["date"]
                })
            
            await self.broadcast({
                'type': MessageType.PENDING_QUEUE_UPDATE.value,
                'count': len(records),
                'records': records,
                'timestamp': datetime.now().isoformat()
            })
            
        except Exception as e:
            logging.error(f"Error broadcasting pending queue: {e}")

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
                # Use Bangkok timezone (UTC+7) for ticket date
                import pytz
                bangkok_tz = pytz.timezone('Asia/Bangkok')
                now_bangkok = datetime.now(bangkok_tz)
                today = now_bangkok.strftime('%Y%m%d')
                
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
                
                # Broadcast pending queue update to all clients
                await self.broadcast_pending_queue()
                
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
                
                logging.info(f"📊 Weigh-out data: Record ID={record_id}, Ticket={found_ticket}")
                logging.info(f"   First Weight (from DB): {first_weight} kg")
                logging.info(f"   Second Weight (current): {current_weight} kg")
                logging.info(f"   Net Weight: {net_weight} kg")
                
                # Update record
                conn.execute("""
                    UPDATE weighing_records 
                    SET second_weight = ?, net_weight = ?, 
                        second_weight_time = datetime('now', 'localtime'), status = 'completed'
                    WHERE id = ?
                """, (current_weight, net_weight, record_id))
                conn.commit()
                
                # Print receipt
                receipt_path = None
                try:
                    receipt_path = await self._print_receipt(found_ticket, plate, farmer_name, 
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
                    'receipt_path': receipt_path,
                    'printed': receipt_path is not None,
                    'timestamp': datetime.now().isoformat()
                })
                
                # Broadcast pending queue update to all clients
                await self.broadcast_pending_queue()
                
                logging.info(f"✅ Weigh-out success: Ticket={found_ticket}, Net={net_weight}kg")
                
            finally:
                conn.close()
                
        except Exception as e:
            logging.error(f"Weigh-out error: {e}")
            await self.send_error(f"ชั่งออกไม่สำเร็จ: {str(e)}")

    async def _print_receipt(self, ticket_no, plate, farmer_name, first_weight, second_weight, net_weight):
        """พิมพ์ใบเสร็จ และ return filepath"""
        import asyncio
        loop = asyncio.get_event_loop()
        filepath = await loop.run_in_executor(None, self._print_receipt_sync, 
                                   ticket_no, plate, farmer_name, 
                                   first_weight, second_weight, net_weight)
        return filepath

    def _print_receipt_sync(self, ticket_no, plate, farmer_name, first_weight, second_weight, net_weight):
        """สร้างและพิมพ์ใบเสร็จ - รูปแบบตามตัวอย่าง อิศราฟาร์ม"""
        import os
        import subprocess
        import sqlite3
        from PIL import Image, ImageDraw, ImageFont
        
        try:
            PRINTER_NAME = "epson"
            IMG_WIDTH = 800
            
            # Directory for receipts
            script_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            ARCHIVE_DIR = os.path.join(script_dir, "data", "receipts")
            os.makedirs(ARCHIVE_DIR, exist_ok=True)
            
            now = datetime.now()
            
            # ==========================================
            # Load settings from database
            # ==========================================
            db_path = os.path.join(script_dir, "data", "local.db")
            farm_name = "อิศราฟาร์ม"
            farm_address = "หมู่บ้านหัวสระ ม.2 ต.หัวทะเล อ.บำเหน็จณรงค์ จ.ชัยภูมิ"
            farm_tel = "081-877-0280, 081-980-8164"
            product_name = "อ้อยสด"
            price_per_kg = 0.00
            
            try:
                conn = sqlite3.connect(db_path)
                cursor = conn.cursor()
                
                # Get settings
                cursor.execute("SELECT key, value FROM settings WHERE key IN ('farm_name', 'farm_address', 'farm_tel')")
                for row in cursor.fetchall():
                    if row[0] == 'farm_name':
                        farm_name = row[1]
                    elif row[0] == 'farm_address':
                        farm_address = row[1]
                    elif row[0] == 'farm_tel':
                        farm_tel = row[1]
                
                # Get price_per_kg from products table
                cursor.execute("SELECT price_per_kg FROM products WHERE name = ? AND is_active = 1", (product_name,))
                price_row = cursor.fetchone()
                if price_row and price_row[0]:
                    price_per_kg = float(price_row[0])
                
                # Get weighing record times
                cursor.execute("""
                    SELECT first_weight_time, second_weight_time 
                    FROM weighing_records 
                    WHERE ticket_no = ?
                """, (ticket_no,))
                record = cursor.fetchone()
                
                # Extract only time (HH:MM) from datetime string
                def extract_time(dt_str):
                    if not dt_str:
                        return now.strftime('%H:%M')
                    try:
                        # Try to parse as datetime with various formats
                        for fmt in ['%Y-%m-%d %H:%M:%S', '%Y-%m-%dT%H:%M:%S', '%d/%m/%Y %H:%M:%S', '%H:%M:%S', '%H:%M']:
                            try:
                                from datetime import datetime as dt
                                parsed = dt.strptime(str(dt_str), fmt)
                                return parsed.strftime('%H:%M')
                            except:
                                continue
                        # If parsing fails, try to extract time with regex
                        import re
                        match = re.search(r'(\d{1,2}):(\d{2})', str(dt_str))
                        if match:
                            return f"{int(match.group(1)):02d}:{match.group(2)}"
                        return now.strftime('%H:%M')
                    except:
                        return now.strftime('%H:%M')
                
                first_time = extract_time(record[0]) if record else now.strftime('%H:%M')
                second_time = extract_time(record[1]) if record else now.strftime('%H:%M')
                
                conn.close()
            except Exception as e:
                logging.warning(f"DB read error: {e}")
                first_time = now.strftime('%H:%M')
                second_time = now.strftime('%H:%M')
            
            # ==========================================
            # Create receipt image (รูปแบบจาก create_receipt_image)
            # ==========================================
            IMG_HEIGHT = 1100
            image = Image.new('1', (IMG_WIDTH, IMG_HEIGHT), 1)
            draw = ImageDraw.Draw(image)
            
            # Load fonts
            font_path_bold = "/usr/share/fonts/truetype/tlwg/Garuda-Bold.ttf"
            font_path_regular = "/usr/share/fonts/truetype/tlwg/Garuda.ttf"
            
            # ตรวจสอบฟอนต์สำรอง
            if not os.path.exists(font_path_bold):
                font_path_bold = "/usr/share/fonts/truetype/tlwg/Waree-Bold.ttf"
            if not os.path.exists(font_path_regular):
                font_path_regular = "/usr/share/fonts/truetype/tlwg/Waree.ttf"
            
            try:
                font_title = ImageFont.truetype(font_path_bold, 48)    # ชื่อฟาร์ม
                font_header = ImageFont.truetype(font_path_bold, 32)   # หัวข้อใหญ่
                font_body = ImageFont.truetype(font_path_regular, 26)  # เนื้อหาปกติ
                font_small = ImageFont.truetype(font_path_regular, 22) # ตัวเล็ก
                font_table = ImageFont.truetype(font_path_regular, 24) # ในตาราง
                font_large = ImageFont.truetype(font_path_bold, 32)    # น้ำหนักสุทธิ
            except:
                font_title = font_header = font_body = font_small = font_table = font_large = ImageFont.load_default()
            
            # ===== ฟังก์ชันช่วยวาดข้อความ =====
            def draw_text_centered(y, text, font):
                """วาดข้อความกึ่งกลาง"""
                bbox = draw.textbbox((0, 0), text, font=font)
                text_width = bbox[2] - bbox[0]
                x = (IMG_WIDTH - text_width) // 2
                draw.text((x, y), text, font=font, fill=0)
                return y + (bbox[3] - bbox[1])
            
            def draw_text_left(x, y, text, font):
                """วาดข้อความชิดซ้าย"""
                draw.text((x, y), text, font=font, fill=0)
                bbox = draw.textbbox((0, 0), text, font=font)
                return y + (bbox[3] - bbox[1])
            
            # ===== 1. ส่วนหัว (Header) =====
            y_pos = 25
            y_pos = draw_text_centered(y_pos, farm_name, font_title)
            y_pos += 5
            if farm_address:
                y_pos = draw_text_centered(y_pos, farm_address, font_small)
                y_pos += 5
            y_pos = draw_text_centered(y_pos, farm_tel, font_body)
            y_pos += 8
            y_pos = draw_text_centered(y_pos, "[ ใบชั่งรับซื้อสินค้า ]", font_header)
            y_pos += 15
            
            # ===== 2. ข้อมูลทั่วไป (2 คอลัมน์) =====
            y_pos += 10
            left_col = 40
            right_col = 420
            line_spacing = 38
            
            # คอลัมน์ซ้าย
            y_left = y_pos
            draw_text_left(left_col, y_left, f"เลขที่  {ticket_no}", font_body)
            y_left += line_spacing
            
            seller_text = farmer_name[:20] if len(farmer_name) > 20 else farmer_name
            draw_text_left(left_col, y_left, f"ผู้ขาย  {seller_text}", font_body)
            y_left += line_spacing
            
            draw_text_left(left_col, y_left, f"สินค้า  {product_name} (001)", font_body)
            
            # คอลัมน์ขวา
            y_right = y_pos
            draw_text_left(right_col, y_right, f"ทะเบียนรถ {plate}", font_body)
            y_right += line_spacing
            draw_text_left(right_col, y_right, f"วันที่   {now.strftime('%d/%m/%Y')}", font_body)
            y_right += line_spacing
            draw_text_left(right_col, y_right, f"ราคา/กก.  {price_per_kg:.3f} บาท", font_body)
            
            y_pos = max(y_left, y_right) + line_spacing + 5
            
            # ===== 3. ตารางการชั่ง =====
            table_top = y_pos
            row_height = 48
            
            # ตำแหน่งคอลัมน์ (x-coordinates)
            col_item = 30
            col_date = 150
            col_time = 350
            col_weight = 520
            col_end = IMG_WIDTH - 30
            
            # สร้างข้อมูล entries
            entries = [
                {"label": "เข้า", "date": now.strftime('%d/%m/%Y'), "time": first_time, "weight": f"{first_weight:,.0f}"},
                {"label": "ออก", "date": now.strftime('%d/%m/%Y'), "time": second_time, "weight": f"{second_weight:,.0f}"}
            ]
            
            # วาดกรอบตาราง
            table_height = row_height * (len(entries) + 1)  # +1 สำหรับหัวตาราง
            draw.rectangle([col_item, table_top, col_end, table_top + table_height], 
                           outline=0, width=2)
            
            # เส้นคอลัมน์ตั้ง
            draw.line([col_date, table_top, col_date, table_top + table_height], fill=0, width=1)
            draw.line([col_time, table_top, col_time, table_top + table_height], fill=0, width=1)
            draw.line([col_weight, table_top, col_weight, table_top + table_height], fill=0, width=1)
            
            # หัวตาราง
            y_header = table_top + 10
            
            bbox_item = draw.textbbox((0, 0), "รายการ", font=font_body)
            item_width = bbox_item[2] - bbox_item[0]
            draw.text((col_item + (col_date - col_item - item_width) // 2, y_header), 
                      "รายการ", font=font_body, fill=0)
            
            bbox_date = draw.textbbox((0, 0), "วันที่", font=font_body)
            date_width = bbox_date[2] - bbox_date[0]
            draw.text((col_date + (col_time - col_date - date_width) // 2, y_header), 
                      "วันที่", font=font_body, fill=0)
            
            bbox_time = draw.textbbox((0, 0), "เวลา", font=font_body)
            time_width = bbox_time[2] - bbox_time[0]
            draw.text((col_time + (col_weight - col_time - time_width) // 2, y_header), 
                      "เวลา", font=font_body, fill=0)
            
            bbox_wh = draw.textbbox((0, 0), "น้ำหนัก (กก.)", font=font_body)
            wh_width = bbox_wh[2] - bbox_wh[0]
            draw.text((col_weight + (col_end - col_weight - wh_width) // 2, y_header), 
                      "น้ำหนัก (กก.)", font=font_body, fill=0)
            
            # เส้นแบ่งหัวตาราง
            draw.line([col_item, table_top + row_height, col_end, table_top + row_height], 
                      fill=0, width=1)
            
            # ข้อมูลในตาราง
            for idx, entry in enumerate(entries):
                y_row = table_top + row_height * (idx + 1) + 10
                
                # คอลัมน์รายการ (กึ่งกลาง)
                bbox_label = draw.textbbox((0, 0), entry['label'], font=font_table)
                label_width = bbox_label[2] - bbox_label[0]
                draw.text((col_item + (col_date - col_item - label_width) // 2, y_row), 
                          entry['label'], font=font_table, fill=0)
                
                # คอลัมน์วันที่ (กึ่งกลาง)
                bbox_d = draw.textbbox((0, 0), entry['date'], font=font_table)
                d_width = bbox_d[2] - bbox_d[0]
                draw.text((col_date + (col_time - col_date - d_width) // 2, y_row), 
                          entry['date'], font=font_table, fill=0)
                
                # คอลัมน์เวลา (กึ่งกลาง)
                bbox_t = draw.textbbox((0, 0), entry['time'], font=font_table)
                t_width = bbox_t[2] - bbox_t[0]
                draw.text((col_time + (col_weight - col_time - t_width) // 2, y_row), 
                          entry['time'], font=font_table, fill=0)
                
                # คอลัมน์น้ำหนัก (ชิดขวา)
                bbox_w = draw.textbbox((0, 0), entry['weight'], font=font_table)
                w_width = bbox_w[2] - bbox_w[0]
                draw.text((col_end - w_width - 15, y_row), 
                          entry['weight'], font=font_table, fill=0)
                
                # เส้นแบ่งแถว
                if idx < len(entries) - 1:
                    draw.line([col_item, table_top + row_height * (idx + 2), 
                              col_end, table_top + row_height * (idx + 2)], 
                             fill=0, width=1)
            
            y_pos = table_top + table_height + 20
            
            # ===== 4. น้ำหนักสุทธิ + ราคาสุทธิ =====
            # คำนวณราคาสุทธิ
            total_price = net_weight * price_per_kg
            
            # แสดงน้ำหนักสุทธิและราคาสุทธิในบรรทัดเดียวกัน
            net_text = f"น้ำหนักสุทธิ: {net_weight:,.0f} กก."
            price_text = f"ราคาสุทธิ: {total_price:,.2f} บาท"
            
            draw_text_left(left_col, y_pos, net_text, font_large)
            # วางราคาสุทธิทางขวา
            bbox_price = draw.textbbox((0, 0), price_text, font=font_large)
            price_width = bbox_price[2] - bbox_price[0]
            draw.text((col_end - price_width, y_pos), price_text, font=font_large, fill=0)
            
            y_pos += 70
            
            # ===== 5. ลายเซ็น =====
            y_sig = y_pos + 20
            dots = "....................."
            section_width = IMG_WIDTH // 3
            
            # ส่วนที่ 1: ผู้ชั่ง/รับสินค้า
            bbox_dots = draw.textbbox((0, 0), dots, font=font_body)
            dots_width = bbox_dots[2] - bbox_dots[0]
            draw.text((section_width // 2 - dots_width // 2, y_sig), dots, font=font_body, fill=0)
            
            bbox_label1 = draw.textbbox((0, 0), "ผู้ชั่ง/รับสินค้า", font=font_small)
            label1_width = bbox_label1[2] - bbox_label1[0]
            draw.text((section_width // 2 - label1_width // 2, y_sig + 35), 
                      "ผู้ชั่ง/รับสินค้า", font=font_small, fill=0)
            
            # ส่วนที่ 2: พนักงานขับรถ/รับเงิน
            draw.text((section_width + section_width // 2 - dots_width // 2, y_sig), 
                      dots, font=font_body, fill=0)
            
            bbox_label2 = draw.textbbox((0, 0), "พนักงานขับรถ/รับเงิน", font=font_small)
            label2_width = bbox_label2[2] - bbox_label2[0]
            draw.text((section_width + section_width // 2 - label2_width // 2, y_sig + 35), 
                      "พนักงานขับรถ/รับเงิน", font=font_small, fill=0)
            
            # ส่วนที่ 3: ผู้จ่ายเงิน
            draw.text((section_width * 2 + section_width // 2 - dots_width // 2, y_sig), 
                      dots, font=font_body, fill=0)
            
            bbox_label3 = draw.textbbox((0, 0), "ผู้จ่ายเงิน", font=font_small)
            label3_width = bbox_label3[2] - bbox_label3[0]
            draw.text((section_width * 2 + section_width // 2 - label3_width // 2, y_sig + 35), 
                      "ผู้จ่ายเงิน", font=font_small, fill=0)
            
            y_pos = y_sig + 80
            
            # ===== 6. Crop & Save & Print =====
            cropped = image.crop((0, 0, IMG_WIDTH, y_pos+130))
            filename = f"receipt_{ticket_no}_{now.strftime('%Y%m%d_%H%M')}.png"
            filepath = os.path.join(ARCHIVE_DIR, filename)
            cropped.save(filepath)
            
            # Print command
            cmd = f"lp -d {PRINTER_NAME} -o media=A5 -o fit-to-page {filepath}"
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                logging.info(f"🖨️ Receipt printed: {filepath}")
            else:
                logging.error(f"Print failed: {result.stderr}")
            
            # Return receipt path for modal display (use web-accessible path)
            return f"/data/receipts/{filename}"
            
        except Exception as e:
            logging.error(f"Print error: {e}")
            return None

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
