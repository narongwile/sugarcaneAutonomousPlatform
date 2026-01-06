# macOS GUI Fix Instructions
## วิธีแก้ปัญหา GUI บน macOS Ventura 13.7.8

## ปัญหาที่พบ

Error: `macOS 13 (1307) or later required, have instead 13 (1306) !`

## สาเหตุ

Error นี้เกิดจาก version check ใน library บางตัว (มักเป็น system library หรือ Python framework) ที่ตรวจสอบ macOS version แบบเข้มงวดเกินไป

## วิธีแก้ไข

### วิธีที่ 1: ใช้ Environment Variable (แนะนำ)

รันคำสั่งนี้ก่อนรัน GUI:

```bash
export PYTHON_SKIP_VERSION_CHECK=1
python3 gui/employee_gui.py
```

หรือสร้าง script สำหรับรัน:

```bash
# สร้างไฟล์ run_gui.sh
cat > run_gui.sh << 'EOF'
#!/bin/bash
export PYTHON_SKIP_VERSION_CHECK=1
python3 gui/employee_gui.py
EOF

chmod +x run_gui.sh
./run_gui.sh
```

### วิธีที่ 2: ใช้ Python อื่น

บางครั้ง Python จาก Homebrew อาจมีปัญหา ให้ลองใช้ Python จาก python.org:

1. ดาวน์โหลด Python จาก https://www.python.org/downloads/
2. ติดตั้ง
3. ใช้ Python ตัวนั้นรัน GUI

### วิธีที่ 3: Update Code (ทำแล้ว)

เราได้ปรับโค้ดให้:
- ตรวจสอบและ bypass version check อัตโนมัติ
- จับ error และแสดงข้อความที่ชัดเจน
- Fallback ไปใช้ API polling ถ้า WebSocket ไม่ทำงาน

## การทดสอบ

```bash
# Test 1: รัน GUI
python3 gui/employee_gui.py

# Test 2: รันด้วย environment variable
export PYTHON_SKIP_VERSION_CHECK=1
python3 gui/employee_gui.py

# Test 3: ตรวจสอบ imports
python3 -c "import tkinter; print('tkinter OK')"
```

## ถ้ายังมีปัญหา

1. **ตรวจสอบ Python version**:
   ```bash
   python3 --version
   # ต้องเป็น 3.8 ขึ้นไป
   ```

2. **ตรวจสอบ tkinter**:
   ```bash
   python3 -c "import tkinter; tkinter.Tk()"
   ```

3. **ติดตั้ง tkinter แยก** (ถ้าจำเป็น):
   ```bash
   brew install python-tk
   ```

4. **ดู error message ฉบับเต็ม**:
   ```bash
   python3 gui/employee_gui.py 2>&1 | tee error.log
   ```

## Alternative: ใช้ Web Interface แทน

ถ้า GUI ยังไม่ทำงาน สามารถใช้ Web Interface แทนได้:

1. รัน backend server:
   ```bash
   python3 main.py
   ```

2. เปิด browser:
   ```
   http://localhost:8000
   ```

Web Interface มีฟีเจอร์เดียวกับ GUI และทำงานบนทุกแพลตฟอร์ม!

