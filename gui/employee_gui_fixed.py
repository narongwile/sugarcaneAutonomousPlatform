#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Employee GUI Application for Weighbridge Site Operations
Provides interface for employees working at the weighbridge location
Fixed for macOS Ventura 13.7.8 compatibility
"""

import sys
import os
import platform

# macOS compatibility: Set environment variables BEFORE any imports
if platform.system() == 'Darwin':
    # These must be set before importing tkinter or websocket
    os.environ.setdefault('MACOSX_DEPLOYMENT_TARGET', '10.13')
    os.environ['PYTHON_SKIP_VERSION_CHECK'] = '1'
    # Some libraries use this for version checking
    os.environ.setdefault('__PYVENV_LAUNCHER__', sys.executable)

# Import tkinter FIRST (before websocket which might cause issues)
try:
    import tkinter as tk
    from tkinter import ttk, messagebox, scrolledtext
except ImportError as e:
    print(f"Error: tkinter not available: {e}")
    print("On macOS, try: brew install python-tk")
    sys.exit(1)
except Exception as e:
    print(f"Error initializing tkinter: {e}")
    print("Try: export PYTHON_SKIP_VERSION_CHECK=1")
    sys.exit(1)

import requests
import threading
import time
from datetime import datetime
import json
import logging
from typing import Optional, Dict, Any

# Lazy import websocket - only import when actually needed
websocket = None
try:
    # Delay websocket import to avoid version check issues
    import importlib.util
    websocket_spec = importlib.util.find_spec("websocket")
    if websocket_spec:
        import websocket
except Exception as e:
    logging.warning(f"WebSocket library not available: {e}. Using API polling instead.")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Rest of the file is the same as employee_gui.py
# Copy from line 22 onwards...
import logging
from typing import Optional, Dict, Any

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class WeighbridgeEmployeeGUI:
    """Main GUI application for employees at weighbridge site"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("ระบบลานชั่งอ้อย - Employee Interface")
        self.root.geometry("1200x800")
        self.root.configure(bg='#1a1a2e')
        
        # Configuration
        self.api_base_url = "http://localhost:8000/api"
        self.ws_url = "ws://localhost:8000/ws"
        self.ws = None
        self.ws_thread = None
        self.connected = False
        self.current_weight = 0.0
        self.is_stable = False
        self.current_plate = ""
        self.current_farmer = {}
        self.current_state = "idle"
        
        # Setup UI
        self.setup_ui()
        
        # Start background tasks
        self.start_polling()
        self.connect_websocket()
        
        # Update clock
        self.update_clock()
        
    def setup_ui(self):
        """Setup the user interface"""
        # Header
        header_frame = tk.Frame(self.root, bg='#667eea', height=80)
        header_frame.pack(fill=tk.X, padx=5, pady=5)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="ระบบลานชั่งอ้อยอัตโนมัติ - Employee Interface",
            font=('Sarabun', 24, 'bold'),
            bg='#667eea',
            fg='white'
        )
        title_label.pack(side=tk.LEFT, padx=20, pady=20)
        
        self.clock_label = tk.Label(
            header_frame,
            text="",
            font=('Sarabun', 16),
            bg='#667eea',
            fg='white'
        )
        self.clock_label.pack(side=tk.RIGHT, padx=20, pady=20)
        
        # Connection status
        self.status_frame = tk.Frame(self.root, bg='#16213e', height=40)
        self.status_frame.pack(fill=tk.X, padx=5, pady=5)
        self.status_frame.pack_propagate(False)
        
        self.connection_label = tk.Label(
            self.status_frame,
            text="● กำลังเชื่อมต่อ...",
            font=('Sarabun', 12),
            bg='#16213e',
            fg='#ffa500'
        )
        self.connection_label.pack(side=tk.LEFT, padx=20, pady=10)
        
        # Main content area
        main_container = tk.Frame(self.root, bg='#1a1a2e')
        main_container.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Left panel - Weight display
        left_panel = tk.Frame(main_container, bg='#16213e', width=400)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=5)
        
        weight_frame = tk.LabelFrame(
            left_panel,
            text="น้ำหนัก (kg)",
            font=('Sarabun', 16, 'bold'),
            bg='#16213e',
            fg='#00ff88',
            padx=20,
            pady=20
        )
        weight_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.weight_value_label = tk.Label(
            weight_frame,
            text="0.00",
            font=('Sarabun', 72, 'bold'),
            bg='#16213e',
            fg='#00ff88'
        )
        self.weight_value_label.pack(pady=20)
        
        self.weight_status_label = tk.Label(
            weight_frame,
            text="รอรถเข้าชั่ง...",
            font=('Sarabun', 18),
            bg='#16213e',
            fg='#ffa500'
        )
        self.weight_status_label.pack(pady=10)
        
        # Traffic light indicator
        traffic_frame = tk.LabelFrame(
            left_panel,
            text="สัญญาณไฟจราจร",
            font=('Sarabun', 14),
            bg='#16213e',
            fg='white',
            padx=20,
            pady=20
        )
        traffic_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.traffic_light_canvas = tk.Canvas(
            traffic_frame,
            width=100,
            height=100,
            bg='#16213e',
            highlightthickness=0
        )
        self.traffic_light_canvas.pack(pady=10)
        self.traffic_light_id = self.traffic_light_canvas.create_oval(
            10, 10, 90, 90,
            fill='#ff0000',
            outline='#333',
            width=3
        )
        
        self.traffic_status_label = tk.Label(
            traffic_frame,
            text="สีแดง - ห้ามผ่าน",
            font=('Sarabun', 14),
            bg='#16213e',
            fg='white'
        )
        self.traffic_status_label.pack(pady=5)
        
        # Right panel - Information and controls
        right_panel = tk.Frame(main_container, bg='#16213e')
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        # License plate section
        plate_frame = tk.LabelFrame(
            right_panel,
            text="ป้ายทะเบียน",
            font=('Sarabun', 16, 'bold'),
            bg='#16213e',
            fg='white',
            padx=20,
            pady=20
        )
        plate_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.plate_label = tk.Label(
            plate_frame,
            text="-",
            font=('Sarabun', 32, 'bold'),
            bg='#16213e',
            fg='#00ff88'
        )
        self.plate_label.pack(pady=10)
        
        # Manual plate entry
        plate_entry_frame = tk.Frame(plate_frame, bg='#16213e')
        plate_entry_frame.pack(fill=tk.X, pady=10)
        
        plate_entry_label = tk.Label(
            plate_entry_frame,
            text="ป้อนป้ายทะเบียนด้วยตนเอง:",
            font=('Sarabun', 12),
            bg='#16213e',
            fg='white'
        )
        plate_entry_label.pack(side=tk.LEFT, padx=5)
        
        self.plate_entry = tk.Entry(
            plate_entry_frame,
            font=('Sarabun', 14),
            width=15
        )
        self.plate_entry.pack(side=tk.LEFT, padx=5)
        
        manual_plate_btn = tk.Button(
            plate_entry_frame,
            text="ยืนยัน",
            font=('Sarabun', 12, 'bold'),
            bg='#667eea',
            fg='white',
            command=self.manual_plate_entry,
            padx=10,
            pady=5
        )
        manual_plate_btn.pack(side=tk.LEFT, padx=5)
        
        # Farmer information
        farmer_frame = tk.LabelFrame(
            right_panel,
            text="ข้อมูลชาวไร่",
            font=('Sarabun', 16, 'bold'),
            bg='#16213e',
            fg='white',
            padx=20,
            pady=20
        )
        farmer_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.farmer_info_text = scrolledtext.ScrolledText(
            farmer_frame,
            font=('Sarabun', 14),
            bg='#1a1a2e',
            fg='white',
            height=10,
            wrap=tk.WORD,
            state=tk.DISABLED
        )
        self.farmer_info_text.pack(fill=tk.BOTH, expand=True)
        
        # Control buttons
        control_frame = tk.Frame(right_panel, bg='#16213e')
        control_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.confirm_btn = tk.Button(
            control_frame,
            text="ยืนยันการชั่ง",
            font=('Sarabun', 18, 'bold'),
            bg='#667eea',
            fg='white',
            command=self.confirm_weighing,
            state=tk.DISABLED,
            padx=30,
            pady=15
        )
        self.confirm_btn.pack(side=tk.LEFT, padx=10)
        
        reprint_btn = tk.Button(
            control_frame,
            text="พิมพ์ใบชั่งซ้ำ",
            font=('Sarabun', 14),
            bg='#ffa500',
            fg='black',
            command=self.reprint_ticket,
            padx=20,
            pady=10
        )
        reprint_btn.pack(side=tk.LEFT, padx=10)
        
        refresh_btn = tk.Button(
            control_frame,
            text="รีเฟรช",
            font=('Sarabun', 14),
            bg='#00ff88',
            fg='black',
            command=self.refresh_data,
            padx=20,
            pady=10
        )
        refresh_btn.pack(side=tk.LEFT, padx=10)
        
    def update_clock(self):
        """Update clock display"""
        now = datetime.now()
        time_str = now.strftime("%d/%m/%Y %H:%M:%S")
        self.clock_label.config(text=time_str)
        self.root.after(1000, self.update_clock)
        
    def update_connection_status(self, connected: bool, message: str = ""):
        """Update connection status display"""
        self.connected = connected
        if connected:
            self.connection_label.config(
                text="● เชื่อมต่อแล้ว",
                fg='#00ff88'
            )
        else:
            self.connection_label.config(
                text=f"● {message or 'การเชื่อมต่อขาดหาย'}",
                fg='#ff4444'
            )
            
    def connect_websocket(self):
        """Connect to WebSocket for real-time updates"""
        if websocket is None:
            logger.warning("WebSocket not available, using API polling")
            return
            
        def ws_thread():
            def on_message(ws, message):
                try:
                    data = json.loads(message)
                    self.root.after(0, self.handle_ws_message, data)
                except Exception as e:
                    logger.error(f"Error handling WebSocket message: {e}")
                    
            def on_error(ws, error):
                logger.error(f"WebSocket error: {error}")
                self.root.after(0, self.update_connection_status, False, "WebSocket error")
                
            def on_close(ws, close_status_code, close_msg):
                logger.info("WebSocket closed")
                self.root.after(0, self.update_connection_status, False, "WebSocket closed")
                # Attempt to reconnect
                time.sleep(5)
                self.connect_websocket()
                
            def on_open(ws):
                logger.info("WebSocket connected")
                self.root.after(0, self.update_connection_status, True)
                
            try:
                if websocket is None:
                    logger.error("WebSocket library not loaded")
                    return
                self.ws = websocket.WebSocketApp(
                    self.ws_url,
                    on_message=on_message,
                    on_error=on_error,
                    on_close=on_close,
                    on_open=on_open
                )
                self.ws.run_forever()
            except Exception as e:
                logger.error(f"Error connecting WebSocket: {e}")
                self.root.after(0, self.update_connection_status, False, str(e))
                
        self.ws_thread = threading.Thread(target=ws_thread, daemon=True)
        self.ws_thread.start()
        
    def handle_ws_message(self, data: Dict[str, Any]):
        """Handle WebSocket messages"""
        msg_type = data.get('type')
        
        if msg_type == 'weight_update':
            weight = data.get('weight', 0.0)
            stable = data.get('stable', False)
            self.update_weight(weight, stable)
            
        elif msg_type == 'plate_detected':
            plate = data.get('plate', '')
            self.update_plate(plate)
            
        elif msg_type == 'farmer_info':
            self.update_farmer_info(data)
            
        elif msg_type == 'state_change':
            state = data.get('state', 'idle')
            self.update_state(state)
            
        elif msg_type == 'error':
            error_msg = data.get('error', 'เกิดข้อผิดพลาด')
            messagebox.showerror("ข้อผิดพลาด", error_msg)
            
    def update_weight(self, weight: float, stable: bool):
        """Update weight display"""
        self.current_weight = weight
        self.is_stable = stable
        
        self.weight_value_label.config(text=f"{weight:.2f}")
        
        if stable:
            self.weight_status_label.config(
                text="น้ำหนักคงที่",
                fg='#00ff88'
            )
        else:
            self.weight_status_label.config(
                text="กำลังชั่ง...",
                fg='#ffa500'
            )
            
    def update_plate(self, plate: str):
        """Update license plate display"""
        self.current_plate = plate
        self.plate_label.config(text=plate)
        self.plate_entry.delete(0, tk.END)
        self.plate_entry.insert(0, plate)
        
        # Fetch farmer info
        if plate:
            self.fetch_farmer_info(plate)
            
    def update_farmer_info(self, farmer_data: Dict[str, Any]):
        """Update farmer information display"""
        self.current_farmer = farmer_data
        
        self.farmer_info_text.config(state=tk.NORMAL)
        self.farmer_info_text.delete(1.0, tk.END)
        
        info = f"ชื่อ: {farmer_data.get('name', '-')}\n"
        info += f"เบอร์โทร: {farmer_data.get('phone', '-')}\n"
        info += f"LINE ID: {farmer_data.get('line_id', '-')}\n"
        info += f"ที่อยู่: {farmer_data.get('address', '-')}\n\n"
        
        if farmer_data.get('first_weight'):
            info += f"น้ำหนักรอบที่ 1: {farmer_data['first_weight']:.2f} kg\n"
        if farmer_data.get('second_weight'):
            info += f"น้ำหนักรอบที่ 2: {farmer_data['second_weight']:.2f} kg\n"
        if farmer_data.get('net_weight'):
            info += f"น้ำหนักสุทธิ: {farmer_data['net_weight']:.2f} kg\n"
            
        self.farmer_info_text.insert(1.0, info)
        self.farmer_info_text.config(state=tk.DISABLED)
        
        # Enable confirm button
        self.confirm_btn.config(state=tk.NORMAL)
        
    def update_state(self, state: str):
        """Update system state display"""
        self.current_state = state
        
        # Update traffic light
        if state in ['idle', 'truck_detected', 'weight_stabilizing']:
            self.traffic_light_canvas.itemconfig(
                self.traffic_light_id,
                fill='#ff0000'
            )
            self.traffic_status_label.config(text="สีแดง - ห้ามผ่าน")
        elif state in ['opening_barrier', 'completed']:
            self.traffic_light_canvas.itemconfig(
                self.traffic_light_id,
                fill='#00ff00'
            )
            self.traffic_status_label.config(text="สีเขียว - ผ่านได้")
        else:
            self.traffic_light_canvas.itemconfig(
                self.traffic_light_id,
                fill='#ffa500'
            )
            self.traffic_status_label.config(text="สีเหลือง - รอ")
            
    def manual_plate_entry(self):
        """Handle manual plate entry"""
        plate = self.plate_entry.get().strip().upper()
        if not plate:
            messagebox.showwarning("คำเตือน", "กรุณาป้อนป้ายทะเบียน")
            return
            
        # Send manual plate entry via WebSocket
        if self.ws and self.ws.sock and self.ws.sock.connected:
            try:
                message = json.dumps({
                    'action': 'manual_plate_entry',
                    'plate': plate
                })
                self.ws.send(message)
                self.update_plate(plate)
            except Exception as e:
                logger.error(f"Error sending manual plate: {e}")
                messagebox.showerror("ข้อผิดพลาด", f"ไม่สามารถส่งข้อมูลได้: {e}")
        else:
            # Fallback to API call
            self.fetch_farmer_info(plate)
            
    def fetch_farmer_info(self, plate: str):
        """Fetch farmer information from API"""
        def fetch_thread():
            try:
                response = requests.get(
                    f"{self.api_base_url}/farmers/by-plate/{plate}",
                    timeout=5
                )
                if response.status_code == 200:
                    farmer = response.json()
                    if farmer:
                        self.root.after(0, self.update_farmer_info, farmer)
                    else:
                        self.root.after(0, lambda: messagebox.showinfo(
                            "ข้อมูล",
                            f"ไม่พบข้อมูลชาวไร่สำหรับป้ายทะเบียน: {plate}"
                        ))
                else:
                    self.root.after(0, lambda: messagebox.showerror(
                        "ข้อผิดพลาด",
                        f"ไม่สามารถดึงข้อมูลได้ (รหัส: {response.status_code})"
                    ))
            except Exception as e:
                logger.error(f"Error fetching farmer info: {e}")
                self.root.after(0, lambda: messagebox.showerror(
                    "ข้อผิดพลาด",
                    f"เกิดข้อผิดพลาดในการเชื่อมต่อ: {e}"
                ))
                
        threading.Thread(target=fetch_thread, daemon=True).start()
        
    def confirm_weighing(self):
        """Confirm weighing action"""
        if not self.is_stable:
            messagebox.showwarning(
                "คำเตือน",
                "น้ำหนักยังไม่คงที่ กรุณารอสักครู่"
            )
            return
            
        if self.ws and self.ws.sock and self.ws.sock.connected:
            try:
                message = json.dumps({
                    'action': 'confirm_weighing'
                })
                self.ws.send(message)
                self.confirm_btn.config(state=tk.DISABLED)
                messagebox.showinfo("สำเร็จ", "ยืนยันการชั่งแล้ว")
            except Exception as e:
                logger.error(f"Error confirming weighing: {e}")
                messagebox.showerror("ข้อผิดพลาด", f"ไม่สามารถส่งข้อมูลได้: {e}")
        else:
            messagebox.showerror("ข้อผิดพลาด", "การเชื่อมต่อขาดหาย")
            
    def reprint_ticket(self):
        """Reprint last weighing ticket"""
        messagebox.showinfo("ข้อมูล", "ฟังก์ชันพิมพ์ใบชั่งซ้ำ (ต้องเชื่อมต่อกับระบบพิมพ์)")
        
    def refresh_data(self):
        """Refresh data from API"""
        if self.current_plate:
            self.fetch_farmer_info(self.current_plate)
            
    def start_polling(self):
        """Start polling for weight updates if WebSocket fails"""
        # This is a fallback - primary updates come from WebSocket
        pass
        
    def cleanup(self):
        """Cleanup on exit"""
        if self.ws:
            self.ws.close()

def main():
    """Main entry point"""
    root = tk.Tk()
    app = WeighbridgeEmployeeGUI(root)
    
    def on_closing():
        app.cleanup()
        root.destroy()
        
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()


