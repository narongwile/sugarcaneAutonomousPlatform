# hardware/printer_service.py
"""
Printer Service for Sugarcane Weighbridge System
ใช้คำสั่ง lp สำหรับพิมพ์ผ่าน CUPS
"""

import logging
import os
import subprocess
from datetime import datetime
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


class TicketPrinter:
    """
    Printer service using lp command (CUPS)
    พิมพ์ผ่าน lp -d epson -o media=A5 -o fit-to-page
    """
    
    def __init__(self, printer_name='epson'):
        """
        Initialize printer service
        
        Args:
            printer_name: ชื่อเครื่องพิมพ์ใน CUPS
        """
        self.printer_name = printer_name
        self.receipts_dir = Path(__file__).parent.parent / "data" / "receipts"
        self.receipts_dir.mkdir(parents=True, exist_ok=True)
        
        logging.info(f"Printer service initialized: {printer_name}")
    
    def print_weighing_ticket(self, data: dict):
        """
        Print weighing ticket with all details
        
        Args:
            data: Dictionary containing weighing data
        """
        try:
            # Create receipt image
            image = self._create_receipt_image(data)
            
            # Save receipt
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            ticket_no = data.get('ticket_no', data.get('record_uuid', 'unknown')[:6])
            filename = f"receipt_{ticket_no}_{timestamp}.png"
            filepath = self.receipts_dir / filename
            image.save(filepath)
            
            # Print using lp command
            cmd = f"lp -d {self.printer_name} -o media=A5 -o fit-to-page {filepath}"
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                logging.info(f"Receipt printed: {filepath}")
            else:
                logging.warning(f"Print warning: {result.stderr}")
            
            return str(filepath)
            
        except Exception as e:
            logging.error(f"Error printing ticket: {e}")
            return None
    
    def _create_receipt_image(self, data: dict) -> Image.Image:
        """Create receipt image using PIL"""
        IMG_WIDTH = 800
        IMG_HEIGHT = 1100
        
        image = Image.new('1', (IMG_WIDTH, IMG_HEIGHT), 1)
        draw = ImageDraw.Draw(image)
        
        # Load fonts
        font_path_bold = "/usr/share/fonts/truetype/tlwg/Garuda-Bold.ttf"
        font_path_regular = "/usr/share/fonts/truetype/tlwg/Garuda.ttf"
        
        if not os.path.exists(font_path_bold):
            font_path_bold = "/usr/share/fonts/truetype/tlwg/Waree-Bold.ttf"
        if not os.path.exists(font_path_regular):
            font_path_regular = "/usr/share/fonts/truetype/tlwg/Waree.ttf"
        
        try:
            font_title = ImageFont.truetype(font_path_bold, 48)
            font_header = ImageFont.truetype(font_path_bold, 32)
            font_body = ImageFont.truetype(font_path_regular, 26)
            font_small = ImageFont.truetype(font_path_regular, 22)
        except IOError:
            font_title = ImageFont.load_default()
            font_header = font_title
            font_body = font_title
            font_small = font_title
        
        def draw_centered(y, text, font):
            bbox = draw.textbbox((0, 0), text, font=font)
            x = (IMG_WIDTH - (bbox[2] - bbox[0])) // 2
            draw.text((x, y), text, font=font, fill=0)
            return y + (bbox[3] - bbox[1])
        
        def draw_left(x, y, text, font):
            draw.text((x, y), text, font=font, fill=0)
            bbox = draw.textbbox((0, 0), text, font=font)
            return y + (bbox[3] - bbox[1])
        
        # Draw receipt content
        now = datetime.now()
        y = 25
        
        # Header
        y = draw_centered(y, "อิศราฟาร์ม", font_title)
        y += 5
        y = draw_centered(y, "หมู่บ้านหัวสระ ม.2 ต.หัวทะเล อ.บำเหน็จณรงค์ จ.ชัยภูมิ", font_small)
        y += 5
        y = draw_centered(y, "081-877-0280, 081-980-8164", font_body)
        y += 8
        y = draw_centered(y, "[ ใบชั่งรับซื้อสินค้า ]", font_header)
        y += 20
        
        # Info section
        left_col = 40
        right_col = 420
        spacing = 38
        
        ticket_no = data.get('ticket_no', '-')
        farmer = data.get('farmer_name', 'เกษตรกรทั่วไป')[:20]
        plate = data.get('license_plate', data.get('plate', '-'))
        first_weight = data.get('first_weight', 0)
        second_weight = data.get('second_weight', 0)
        net_weight = data.get('net_weight', abs(first_weight - second_weight))
        
        draw_left(left_col, y, f"เลขที่  {ticket_no}", font_body)
        draw_left(right_col, y, f"ทะเบียนรถ {plate}", font_body)
        y += spacing
        draw_left(left_col, y, f"ผู้ขาย  {farmer}", font_body)
        draw_left(right_col, y, f"วันที่   {now.strftime('%d/%m/%Y')}", font_body)
        y += spacing + 20
        
        # Weight table
        col_item = 30
        col_date = 150
        col_time = 350
        col_weight = 520
        col_end = IMG_WIDTH - 30
        row_height = 48
        table_height = row_height * 3
        
        draw.rectangle([col_item, y, col_end, y + table_height], outline=0, width=2)
        draw.line([col_date, y, col_date, y + table_height], fill=0)
        draw.line([col_time, y, col_time, y + table_height], fill=0)
        draw.line([col_weight, y, col_weight, y + table_height], fill=0)
        
        draw.text((col_item + 30, y + 10), "รายการ", font=font_body, fill=0)
        draw.text((col_date + 60, y + 10), "วันที่", font=font_body, fill=0)
        draw.text((col_time + 40, y + 10), "เวลา", font=font_body, fill=0)
        draw.text((col_weight + 30, y + 10), "น้ำหนัก (กก.)", font=font_body, fill=0)
        
        draw.line([col_item, y + row_height, col_end, y + row_height], fill=0)
        draw.line([col_item, y + row_height * 2, col_end, y + row_height * 2], fill=0)
        
        draw.text((col_item + 40, y + row_height + 10), "เข้า", font=font_body, fill=0)
        draw.text((col_date + 30, y + row_height + 10), now.strftime("%d/%m/%Y"), font=font_body, fill=0)
        draw.text((col_time + 40, y + row_height + 10), now.strftime("%H:%M"), font=font_body, fill=0)
        draw.text((col_weight + 60, y + row_height + 10), f"{first_weight:,.0f}", font=font_body, fill=0)
        
        draw.text((col_item + 40, y + row_height * 2 + 10), "ออก", font=font_body, fill=0)
        draw.text((col_date + 30, y + row_height * 2 + 10), now.strftime("%d/%m/%Y"), font=font_body, fill=0)
        draw.text((col_time + 40, y + row_height * 2 + 10), now.strftime("%H:%M"), font=font_body, fill=0)
        draw.text((col_weight + 60, y + row_height * 2 + 10), f"{second_weight:,.0f}", font=font_body, fill=0)
        
        y += table_height + 30
        
        # Net weight
        draw_left(left_col, y, f"น้ำหนักสุทธิ: {net_weight:,.0f} กก.", font_header)
        y += 60
        
        # Signatures
        dots = "......................."
        section_width = IMG_WIDTH // 3
        
        draw.text((section_width // 2 - 60, y), dots, font=font_body, fill=0)
        draw.text((section_width // 2 - 50, y + 35), "ผู้ชั่ง/รับสินค้า", font=font_small, fill=0)
        
        draw.text((section_width + section_width // 2 - 60, y), dots, font=font_body, fill=0)
        draw.text((section_width + section_width // 2 - 70, y + 35), "พนักงานขับรถ/รับเงิน", font=font_small, fill=0)
        
        draw.text((section_width * 2 + section_width // 2 - 60, y), dots, font=font_body, fill=0)
        draw.text((section_width * 2 + section_width // 2 - 40, y + 35), "ผู้จ่ายเงิน", font=font_small, fill=0)
        
        y += 80
        
        # Crop to actual content
        cropped = image.crop((0, 0, IMG_WIDTH, y))
        
        return cropped