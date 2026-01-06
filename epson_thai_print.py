#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
โปรแกรมพิมพ์ใบชั่งรับซื้ออ้อยแบบกระดาษต่อเนื่อง
สำหรับเครื่องพิมพ์ Epson LQ-310 (Dot Matrix)
รองรับการบันทึกภาพใบเสร็จทุกครั้ง
"""

import sys
import subprocess
from PIL import Image, ImageDraw, ImageFont
import os
from datetime import datetime

# ===== การตั้งค่า =====
PRINTER_NAME = "Epson"  # ตรวจสอบชื่อด้วย: lpstat -p

# ขนาดกระดาษต่อเนื่อง (Continuous Paper)
# กว้าง 9.5 นิ้ว = ประมาณ 800 pixels (ความละเอียด 85 DPI)
# สูงปรับตามเนื้อหา
IMG_WIDTH = 800
IMG_HEIGHT = 1100

# โฟลเดอร์สำหรับบันทึกภาพใบเสร็จ
# Use local path relative to script (works for development and production)
ARCHIVE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "receipts")
os.makedirs(ARCHIVE_DIR, exist_ok=True)

# ===== ข้อมูลสำหรับพิมพ์ =====
def get_weighing_data():
    """ข้อมูลจากระบบ - ปรับให้เชื่อมต่อกับ Database จริง"""
    return {
        "farm_name": "อิศราฟาร์ม",
        "farm_address": "ม.2 ต.หัวทะเล อ.บำเหน็จณรงค์ จ.ชัยภูมิ",
        "farm_tel": "081-877-0280, 081-980-8164",
        "document_title": "[ ใบชั่งรับซื้อสินค้า ]",
        
        # ข้อมูลหลัก
        "ticket_no": "012942",
        "date": "25/11/2025",
        "seller": "เกษตรกรทั่วไป (00)",
        "plate": "83-9542",
        "product": "อ้อยสด (001)",
        "price_per_kg": "0.000",
        "moisture": "",  # เช่น "15%"
        
        # ตารางการชั่ง
        "entries": [
            {"label": "เข้า", "date": "25/11/2025", "time": "09:33", "weight": "12,570"},
            {"label": "ออก", "date": "25/11/2025", "time": "09:34", "weight": "12,570"}
        ],
        
        # ส่วนหักและสรุป
        "deduct_moisture_pc": "0",
        "deduct_moisture_kg": "0",
        "deduct_impure": "0",
        "warehouse": "000000",
        
        # การคำนวณเงิน
        "net_remain": "0",
        "total_deduct_w": "0",
        "net_final": "0",
        "amount": "0",
        "deduct_money": "0",
        "final_money": "0"
    }

def create_receipt_image(data):
    """
    สร้างภาพใบชั่งตามรูปแบบที่กำหนด
    
    Args:
        data (dict): ข้อมูลสำหรับพิมพ์
    
    Returns:
        PIL.Image: ภาพใบชั่งที่สร้างเสร็จ
    """
    
    # สร้างภาพพื้นหลังสีขาว (Mode '1' = 1-bit black and white)
    image = Image.new('1', (IMG_WIDTH, IMG_HEIGHT), 1)
    draw = ImageDraw.Draw(image)
    
    # ===== โหลดฟอนต์ =====
    font_path_bold = "/usr/share/fonts/truetype/tlwg/Garuda-Bold.ttf"
    font_path_regular = "/usr/share/fonts/truetype/tlwg/Garuda.ttf"
    
    # ตรวจสอบฟอนต์สำรอง
    if not os.path.exists(font_path_bold):
        font_path_bold = "/usr/share/fonts/truetype/tlwg/Waree-Bold.ttf"
    if not os.path.exists(font_path_regular):
        font_path_regular = "/usr/share/fonts/truetype/tlwg/Waree.ttf"
    
    try:
        font_title = ImageFont.truetype(font_path_bold, 48)   # ชื่อฟาร์ม
        font_header = ImageFont.truetype(font_path_bold, 32)  # หัวข้อใหญ่
        font_body = ImageFont.truetype(font_path_regular, 26) # เนื้อหาปกติ
        font_small = ImageFont.truetype(font_path_regular, 22) # ตัวเล็ก
        font_table = ImageFont.truetype(font_path_regular, 24) # ในตาราง
    except IOError:
        print("❌ ไม่พบฟอนต์ภาษาไทย กรุณารัน: sudo apt install fonts-thai-tlwg")
        sys.exit(1)
    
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
    
    def draw_text_right(x, y, text, font, max_width):
        """วาดข้อความชิดขวา"""
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        draw.text((x + max_width - text_width, y), text, font=font, fill=0)
        return y + (bbox[3] - bbox[1])
    
    # ===== 1. ส่วนหัว (Header) =====
    y_pos = 25
    y_pos = draw_text_centered(y_pos, data['farm_name'], font_title)
    y_pos += 5
    # แสดงที่อยู่ก่อนเบอร์โทร
    if data.get('farm_address'):
        y_pos = draw_text_centered(y_pos, data['farm_address'], font_small)
        y_pos += 5
    y_pos = draw_text_centered(y_pos, data['farm_tel'], font_body)
    y_pos += 8
    y_pos = draw_text_centered(y_pos, data['document_title'], font_header)
    y_pos += 15
    
    # ===== 2. ข้อมูลทั่วไป (2 คอลัมน์) =====
    y_pos += 10
    left_col = 40
    right_col = 420
    line_spacing = 38
    
    # คอลัมน์ซ้าย
    y_left = y_pos
    draw_text_left(left_col, y_left, f"เลขที่  {data['ticket_no']}", font_body)
    y_left += line_spacing
    
    seller_text = data['seller']
    if len(seller_text) > 20:
        seller_text = seller_text[:20]
    draw_text_left(left_col, y_left, f"ผู้ขาย  {seller_text}", font_body)
    y_left += line_spacing
    
    product_text = data['product']
    if len(product_text) > 20:
        product_text = product_text[:20]
    draw_text_left(left_col, y_left, f"สินค้า  {product_text}", font_body)
    
    # คอลัมน์ขวา
    y_right = y_pos
    draw_text_left(right_col, y_right, f"ทะเบียนรถ {data['plate']}", font_body)
    y_right += line_spacing
    draw_text_left(right_col, y_right, f"วันที่   {data['date']}", font_body)
    y_right += line_spacing
    
    price_text = f"{data['price_per_kg']} บาท"
    draw_text_left(right_col, y_right, f"ราคา/กก.  {price_text}", font_body)
    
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
    
    # วาดกรอบตาราง
    table_height = row_height * (len(data['entries']) + 1)  # +1 สำหรับหัวตาราง
    draw.rectangle([col_item, table_top, col_end, table_top + table_height], 
                   outline=0, width=2)
    
    # เส้นคอลัมน์ตั้ง
    draw.line([col_date, table_top, col_date, table_top + table_height], fill=0, width=1)
    draw.line([col_time, table_top, col_time, table_top + table_height], fill=0, width=1)
    draw.line([col_weight, table_top, col_weight, table_top + table_height], fill=0, width=1)
    
    # หัวตาราง
    y_header = table_top + 10
    # draw_text_centered(y_header, "รายการ", font_body)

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
    
    bbox_weight = draw.textbbox((0, 0), "น้ำหนัก (กก.)", font=font_body)
    weight_width = bbox_weight[2] - bbox_weight[0]
    draw.text((col_weight + (col_end - col_weight - weight_width) // 2, y_header), 
              "น้ำหนัก (กก.)", font=font_body, fill=0)
    
    # เส้นแบ่งหัวตาราง
    draw.line([col_item, table_top + row_height, col_end, table_top + row_height], 
              fill=0, width=1)
    
    # ข้อมูลในตาราง
    for idx, entry in enumerate(data['entries']):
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
        if idx < len(data['entries']) - 1:
            draw.line([col_item, table_top + row_height * (idx + 2), 
                      col_end, table_top + row_height * (idx + 2)], 
                     fill=0, width=1)
    
    y_pos = table_top + table_height + 20
    
    # ===== 4. ส่วนหักและสรุป =====
    y_summary = y_pos
    
    # ฝั่งซ้าย: การหัก
    deduct_items = [
        f"หักความชื้น {data['deduct_moisture_pc']}%  : {data['deduct_moisture_kg']} กก.",
        f"หักสิ่งเจือปน     : {data['deduct_impure']} กก.",
        f"คลังสินค้า       : {data['warehouse']}"
    ]
    
    for item in deduct_items:
        draw_text_left(left_col, y_summary, item, font_body)
        y_summary += line_spacing
    
    # ฝั่งขวา: กล่องสรุปเงิน
    box_left = 400
    box_top = y_pos - 5
    box_width = col_end - box_left
    box_height = 260
    
    draw.rectangle([box_left, box_top, col_end, box_top + box_height], 
                   outline=0, width=2)
    
    # รายการเงิน
    money_items = [
        ("นน.คงเหลือ", f"{data['net_remain']} กก."),
        ("รวมหักน้ำหนัก", f"{data['total_deduct_w']} กก."),
        ("นน.สุทธิ", f"{data['net_final']} กก."),
        ("จำนวนเงิน", f"{data['amount']} บ."),
        ("หักเงิน", f"{data['deduct_money']} บ."),
        ("เงินคงเหลือ", f"*** {data['final_money']} ***")
    ]
    
    y_money = box_top + 15
    for label, value in money_items:
        draw_text_left(box_left + 15, y_money, label, font_body)
        
        bbox_val = draw.textbbox((0, 0), value, font=font_body)
        val_width = bbox_val[2] - bbox_val[0]
        draw.text((col_end - val_width - 15, y_money), value, font=font_body, fill=0)
        
        y_money += 40
    
    y_pos = box_top + box_height + 30
    
    # ===== 5. ลายเซ็น =====
    y_sig = y_pos + 20
    dots = "....................."
    
    # แบ่ง 3 ส่วนเท่าๆ กัน
    section_width = IMG_WIDTH // 3
    
    # ส่วนที่ 1: ผู้ชั่ง/รับสินค้า
    bbox_dots = draw.textbbox((0, 0), dots, font=font_body)
    dots_width = bbox_dots[2] - bbox_dots[0]
    draw.text((section_width // 2 - dots_width // 2, y_sig), dots, font=font_body, fill=0)
    
    bbox_label1 = draw.textbbox((0, 0), "ผู้ชั่ง/รับสินค้า", font=font_small)
    label1_width = bbox_label1[2] - bbox_label1[0]
    draw.text((section_width // 2 - label1_width // 2, y_sig + 35), 
              "ผู้ชั่ง/รับสินค้า", font=font_small, fill=0)
    
    # ส่วนที่ 2: ผู้รับเงิน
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
    
    return image

def save_receipt_image(image, ticket_no):
    """
    บันทึกภาพใบเสร็จพร้อม timestamp
    
    Args:
        image: PIL Image object
        ticket_no: หมายเลขใบเสร็จ
    
    Returns:
        str: path ของไฟล์ที่บันทึก
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"receipt_{ticket_no}_{timestamp}.png"
    filepath = os.path.join(ARCHIVE_DIR, filename)
    
    image.save(filepath)
    print(f"✅ บันทึกภาพใบเสร็จ: {filepath}")
    
    return filepath

def print_receipt(image_path):
    """
    ส่งคำสั่งพิมพ์ไปยังเครื่องพิมพ์
    
    Args:
        image_path: path ของไฟล์ภาพที่จะพิมพ์
    
    Returns:
        bool: สำเร็จหรือไม่
    """
    cmd = f"lp -d {PRINTER_NAME} -o media=A5 -o fit-to-page {image_path}"
    
    try:
        subprocess.run(cmd, shell=True, check=True)
        print("🖨️  ส่งคำสั่งพิมพ์เรียบร้อย")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ เกิดข้อผิดพลาดในการพิมพ์: {e}")
        return False

def main():
    """ฟังก์ชันหลักสำหรับสร้างและพิมพ์ใบชั่ง"""
    
    print("=" * 60)
    print("โปรแกรมพิมพ์ใบชั่งรับซื้ออ้อย (กระดาษต่อเนื่อง)")
    print("=" * 60)
    print()
    
    # ตรวจสอบฟอนต์
    if not os.path.exists("/usr/share/fonts/truetype/tlwg"):
        print("⚠️  คำเตือน: ไม่พบฟอนต์ภาษาไทย")
        print("กรุณาติดตั้ง: sudo apt install fonts-thai-tlwg")
        return
    
    # ดึงข้อมูลจากระบบ
    data = get_weighing_data()
    
    # สร้างภาพใบเสร็จ
    print("📄 กำลังสร้างใบเสร็จ...")
    receipt_image = create_receipt_image(data)
    
    # บันทึกภาพ
    saved_path = save_receipt_image(receipt_image, data['ticket_no'])
    
    # พิมพ์ใบเสร็จ
    print(f"🖨️  กำลังส่งพิมพ์ไปยัง {PRINTER_NAME}...")
    success = print_receipt(saved_path)
    
    if success:
        print()
        print("=" * 60)
        print("✅ เสร็จสิ้นกระบวนการทั้งหมด")
        print(f"   - ใบเสร็จเลขที่: {data['ticket_no']}")
        print(f"   - บันทึกไว้ที่: {saved_path}")
        print("=" * 60)
    else:
        print()
        print("=" * 60)
        print("⚠️  พิมพ์ไม่สำเร็จ แต่ภาพถูกบันทึกไว้แล้ว")
        print("=" * 60)

if __name__ == "__main__":
    main()
