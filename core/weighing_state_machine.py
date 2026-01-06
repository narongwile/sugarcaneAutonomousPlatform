# core/weighing_state_machine.py
from enum import Enum
from typing import Optional, List, Callable, Dict, Any
import asyncio
import logging
from datetime import datetime
import uuid
import sqlite3

class WeighingState(Enum):
    IDLE = "idle"
    TRUCK_DETECTED = "truck_detected"
    WEIGHT_STABILIZING = "weight_stabilizing"
    WEIGHT_CAPTURED = "weight_captured"
    PLATE_RECOGNIZING = "plate_recognizing"
    FARMER_CONFIRMED = "farmer_confirmed"
    PRINTING_TICKET = "printing_ticket"
    OPENING_BARRIER = "opening_barrier"
    COMPLETED = "completed"

class WeighingStateMachine:
    def __init__(self, hardware_controllers):
        self.state = WeighingState.IDLE
        self.weight_reader = hardware_controllers.get('weight')
        self.camera_ocr = hardware_controllers.get('camera')
        self.gpio_ctrl = hardware_controllers.get('gpio')
        self.printer = hardware_controllers.get('printer')
        self.line_api = hardware_controllers.get('line')
        
        self.current_session = {}
        self.callbacks: List[Callable] = []
        
        # Database connection
        from config.config_manager import ConfigurationManager
        self.config = ConfigurationManager()
        self.db_path = self.config.get('database.local_db_path', 'data/local.db')
        
    async def run(self):
        """Main state machine loop"""
        while True:
            if self.state == WeighingState.IDLE:
                await self.handle_idle_state()
                
            elif self.state == WeighingState.TRUCK_DETECTED:
                await self.handle_truck_detected()
                
            elif self.state == WeighingState.WEIGHT_STABILIZING:
                await self.handle_weight_stabilizing()
                
            elif self.state == WeighingState.WEIGHT_CAPTURED:
                await self.handle_weight_captured()
                
            elif self.state == WeighingState.PLATE_RECOGNIZING:
                await self.handle_plate_recognizing()
                
            elif self.state == WeighingState.FARMER_CONFIRMED:
                await self.handle_farmer_confirmed()
                
            elif self.state == WeighingState.PRINTING_TICKET:
                await self.handle_printing_ticket()
                
            elif self.state == WeighingState.OPENING_BARRIER:
                await self.handle_opening_barrier()
                
            elif self.state == WeighingState.COMPLETED:
                await self.handle_completed()
            
            await asyncio.sleep(0.1)
    
    async def handle_idle_state(self):
        """Waiting for truck to enter weighbridge"""
        if not self.weight_reader:
            await asyncio.sleep(0.1)
            return
            
        current_weight = self.weight_reader.current_weight
        
        if current_weight > 500:  # Minimum truck weight threshold (kg)
            self.state = WeighingState.TRUCK_DETECTED
            self.current_session = {
                'start_time': datetime.now(),
                'session_id': str(uuid.uuid4())
            }
            await self.notify_callbacks({
                'type': 'state_change',
                'state': 'truck_detected'
            })
    
    async def handle_truck_detected(self):
        """Truck detected on scale"""
        # Turn traffic light to RED
        if self.gpio_ctrl:
            await self.gpio_ctrl.set_traffic_light('red')
        
        # Wait for weight to stabilize
        self.state = WeighingState.WEIGHT_STABILIZING
        await self.notify_callbacks({
            'type': 'state_change',
            'state': 'weight_stabilizing'
        })
    
    async def handle_weight_stabilizing(self):
        """Waiting for weight to become stable"""
        if not self.weight_reader:
            await asyncio.sleep(0.1)
            return
            
        # Send weight updates
        if self.weight_reader.current_weight:
            await self.notify_callbacks({
                'type': 'weight_update',
                'weight': self.weight_reader.current_weight,
                'stable': self.weight_reader.is_stable
            })
        
        if self.weight_reader.is_stable:
            # Weight is stable, capture it
            self.current_session['weight'] = self.weight_reader.current_weight
            self.state = WeighingState.WEIGHT_CAPTURED
            await self.notify_callbacks({
                'type': 'state_change',
                'state': 'weight_captured'
            })
    
    async def handle_weight_captured(self):
        """Weight captured, now recognize license plate"""
        self.state = WeighingState.PLATE_RECOGNIZING
        await self.notify_callbacks({
            'type': 'state_change',
            'state': 'plate_recognizing'
        })
        
        # Trigger camera OCR for Thai license plate
        plate_data = None
        if self.camera_ocr:
            try:
                # Capture and recognize Thai license plate
                plate_data = await self.camera_ocr.capture_and_recognize(attempts=3)
                
                # Handle new return format
                if plate_data:
                    # Extract plate number from new format
                    plate_number = plate_data.get('plate_number', '')
                    confidence = plate_data.get('confidence', 0.0)
                    
                    # Check confidence threshold
                    if confidence < 0.5:
                        logging.warning(f"Low OCR confidence: {confidence:.2f} for plate: {plate_number}")
                    
                    # Store in session
                    self.current_session['plate_data'] = {
                        'plate_number': plate_number,
                        'confidence': confidence,
                        'raw_text': plate_data.get('raw_text', ''),
                        'image_path': plate_data.get('image_path', ''),
                        'timestamp': plate_data.get('timestamp', '')
                    }
                    
                    # Send plate detection notification
                    if plate_number:
                        await self.notify_callbacks({
                            'type': 'plate_detected',
                            'plate': plate_number,
                            'confidence': confidence
                        })
                    
                    # Lookup farmer information from database
                    farmer_info = await self.lookup_farmer(plate_number)
                    self.current_session['farmer'] = farmer_info
                    
                    # Send farmer info
                    await self.notify_callbacks({
                        'type': 'farmer_info',
                        'plate': plate_number,
                        'name': farmer_info.get('name', '-'),
                        'phone': farmer_info.get('phone', '-'),
                        'first_weight': self.current_session.get('weight')
                    })
                else:
                    # OCR failed
                    logging.warning("OCR failed to detect license plate")
                    self.current_session['plate_data'] = {'plate_number': '', 'confidence': 0}
                    self.current_session['farmer'] = {'id': None, 'name': 'ไม่พบข้อมูล', 'phone': '-'}
                    
            except Exception as e:
                logging.error(f"Error capturing plate: {e}", exc_info=True)
                plate_data = {'plate_number': '', 'confidence': 0}
                self.current_session['plate_data'] = plate_data
                self.current_session['farmer'] = {'id': None, 'name': 'เกิดข้อผิดพลาด', 'phone': '-'}
        else:
            # No camera available
            logging.warning("Camera OCR not available")
            plate_data = {'plate_number': '', 'confidence': 0}
            self.current_session['plate_data'] = plate_data
            self.current_session['farmer'] = {'id': None, 'name': 'กล้องไม่พร้อม', 'phone': '-'}
        
        # Wait for operator confirmation
        await self.request_operator_confirmation()
    
    async def handle_farmer_confirmed(self):
        """Operator confirmed farmer information"""
        plate_data = self.current_session.get('plate_data', {})
        plate_number = plate_data.get('plate_number', '')
        
        if not plate_number:
            logging.warning("No plate number in session")
            self.state = WeighingState.IDLE
            return
        
        # Determine if this is first or second weighing
        existing_record = await self.check_existing_session(plate_number)
        
        farmer_info = self.current_session.get('farmer', {})
        farmer_id = farmer_info.get('id')
        current_weight = self.current_session.get('weight', 0)
        
        if existing_record and existing_record.get('second_weight') is None:
            # This is second weighing
            first_weight = existing_record.get('first_weight', 0)
            net_weight = abs(first_weight - current_weight)
            
            await self.update_weighing_record(
                existing_record['id'],
                second_weight=current_weight,
                net_weight=net_weight
            )
            
            self.current_session['net_weight'] = net_weight
            self.current_session['record_type'] = 'second'
        else:
            # This is first weighing
            await self.create_weighing_record(
                license_plate=plate_number,
                farmer_id=farmer_id,
                first_weight=current_weight
            )
            self.current_session['record_type'] = 'first'
        
        self.state = WeighingState.PRINTING_TICKET
        await self.notify_callbacks({
            'type': 'state_change',
            'state': 'printing_ticket'
        })
    
    async def handle_printing_ticket(self):
        """Print weighing ticket"""
        ticket_data = self.prepare_ticket_data()
        
        # Print ticket if printer available
        if self.printer:
            try:
                self.printer.print_weighing_ticket(ticket_data)
            except Exception as e:
                logging.error(f"Error printing ticket: {e}")
        
        # Send Line notification to farmer
        await self.send_line_notification(ticket_data)
        
        self.state = WeighingState.OPENING_BARRIER
        await self.notify_callbacks({
            'type': 'state_change',
            'state': 'opening_barrier'
        })
    
    async def handle_opening_barrier(self):
        """Open barrier and change traffic light"""
        # Change traffic light to GREEN
        if self.gpio_ctrl:
            try:
                await self.gpio_ctrl.set_traffic_light('green')
                # Open barrier
                await self.gpio_ctrl.open_barrier()
            except Exception as e:
                logging.error(f"Error controlling barrier: {e}")
        
        self.state = WeighingState.COMPLETED
        await self.notify_callbacks({
            'type': 'state_change',
            'state': 'completed'
        })
    
    async def handle_completed(self):
        """Weighing session completed"""
        # Wait for truck to leave (weight drops below threshold)
        if self.weight_reader and self.weight_reader.current_weight < 100:
            # Close barrier
            if self.gpio_ctrl:
                await self.gpio_ctrl.close_barrier()
            
            # Reset to IDLE
            self.current_session = {}
            self.state = WeighingState.IDLE
            await self.notify_callbacks({
                'type': 'state_change',
                'state': 'idle'
            })
    
    async def notify_callbacks(self, data: Dict[str, Any]):
        """Notify all registered callbacks"""
        from core.websocket_manager import connection_manager
        await connection_manager.broadcast(data)
        
        for callback in self.callbacks:
            try:
                if asyncio.iscoroutinefunction(callback):
                    await callback(data)
                else:
                    callback(data)
            except Exception as e:
                logging.error(f"Error in callback: {e}")
    
    async def check_existing_session(self, license_plate: str) -> Optional[Dict]:
        """Check if there's an existing weighing session for this plate"""
        try:
            db = sqlite3.connect(self.db_path)
            db.row_factory = sqlite3.Row
            cursor = db.execute("""
                SELECT * FROM weighing_records
                WHERE license_plate = ? AND second_weight IS NULL
                ORDER BY created_at DESC LIMIT 1
            """, (license_plate,))
            row = cursor.fetchone()
            db.close()
            
            return dict(row) if row else None
        except Exception as e:
            logging.error(f"Error checking existing session: {e}")
            return None
    
    async def create_weighing_record(self, license_plate: str, farmer_id: Optional[int], first_weight: float):
        """Create a new weighing record"""
        try:
            db = sqlite3.connect(self.db_path)
            record_uuid = str(uuid.uuid4())
            
            # Get farmer name if farmer_id provided
            farmer_name = None
            if farmer_id:
                cursor = db.execute("SELECT name FROM farmers WHERE id = ?", (farmer_id,))
                result = cursor.fetchone()
                farmer_name = result[0] if result else None
            
            db.execute("""
                INSERT INTO weighing_records (
                    record_uuid, license_plate, farmer_id, farmer_name,
                    first_weight, first_weight_time, status
                ) VALUES (?, ?, ?, ?, ?, ?, 'pending')
            """, (
                record_uuid, license_plate, farmer_id, farmer_name,
                first_weight, datetime.now()
            ))
            db.commit()
            db.close()
            
            logging.info(f"Created weighing record: {record_uuid}")
            return record_uuid
        except Exception as e:
            logging.error(f"Error creating weighing record: {e}")
            if db:
                db.rollback()
                db.close()
            return None
    
    async def update_weighing_record(self, record_id: int, second_weight: float = None, net_weight: float = None):
        """Update existing weighing record"""
        try:
            db = sqlite3.connect(self.db_path)
            
            updates = []
            params = []
            
            if second_weight is not None:
                updates.append("second_weight = ?")
                params.append(second_weight)
                updates.append("second_weight_time = ?")
                params.append(datetime.now())
            
            if net_weight is not None:
                updates.append("net_weight = ?")
                params.append(net_weight)
                updates.append("status = 'completed'")
            
            if updates:
                params.append(record_id)
                query = f"UPDATE weighing_records SET {', '.join(updates)} WHERE id = ?"
                db.execute(query, params)
                db.commit()
            
            db.close()
            logging.info(f"Updated weighing record: {record_id}")
        except Exception as e:
            logging.error(f"Error updating weighing record: {e}")
            if db:
                db.rollback()
                db.close()
    
    async def lookup_farmer(self, license_plate: str) -> Dict[str, Any]:
        """Lookup farmer information by license plate"""
        try:
            db = sqlite3.connect(self.db_path)
            db.row_factory = sqlite3.Row
            
            # First try to find from recent weighing records
            cursor = db.execute("""
                SELECT DISTINCT f.* FROM farmers f
                JOIN weighing_records w ON w.farmer_id = f.id
                WHERE w.license_plate = ?
                ORDER BY w.created_at DESC LIMIT 1
            """, (license_plate,))
            row = cursor.fetchone()
            db.close()
            
            if row:
                return dict(row)
            
            return {'id': None, 'name': 'ไม่พบข้อมูล', 'phone': '-', 'line_id': None}
        except Exception as e:
            logging.error(f"Error looking up farmer: {e}")
            return {'id': None, 'name': 'เกิดข้อผิดพลาด', 'phone': '-', 'line_id': None}
    
    async def request_operator_confirmation(self):
        """Request operator confirmation (waits for callback)"""
        await self.notify_callbacks({
            'type': 'state_change',
            'state': 'farmer_confirmed',
            'data': self.current_session
        })
    
    def prepare_ticket_data(self) -> Dict[str, Any]:
        """Prepare ticket printing data"""
        return {
            'record_uuid': self.current_session.get('session_id', ''),
            'license_plate': self.current_session.get('plate_data', {}).get('plate_number', ''),
            'farmer_name': self.current_session.get('farmer', {}).get('name', ''),
            'first_weight': self.current_session.get('weight', 0),
            'second_weight': self.current_session.get('second_weight'),
            'net_weight': self.current_session.get('net_weight'),
            'record_type': self.current_session.get('record_type', 'first'),
            'timestamp': datetime.now().isoformat()
        }
    
    async def send_line_notification(self, ticket_data: Dict[str, Any]):
        """Send LINE notification to farmer"""
        if self.line_api and ticket_data.get('record_type') == 'second':
            try:
                message = f"""
ยืนยันการชั่งอ้อย

ป้ายทะเบียน: {ticket_data['license_plate']}
น้ำหนักสุทธิ: {ticket_data.get('net_weight', 0):.2f} kg

ขอบคุณค่ะ
                """
                await self.line_api.send_notification(message)
            except Exception as e:
                logging.error(f"Error sending LINE notification: {e}")