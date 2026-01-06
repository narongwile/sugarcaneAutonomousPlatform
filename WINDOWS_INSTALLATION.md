# Windows Installation Guide
## คู่มือการติดตั้งบน Windows

## วิธีที่ 1: ใช้ไฟล์ติดตั้ง (.exe Installer)

### 1. ดาวน์โหลดไฟล์ติดตั้ง
- ดาวน์โหลด `SugarcaneWeighbridge_Setup.exe`

### 2. ติดตั้ง
1. Double-click ที่ไฟล์ `SugarcaneWeighbridge_Setup.exe`
2. Follow installation wizard
3. เลือกโฟลเดอร์ที่ต้องการติดตั้ง (default: `C:\Program Files\Sugarcane Weighbridge System`)
4. คลิก "Install"
5. รอให้ติดตั้งเสร็จ

### 3. เปิดใช้งาน
- คลิกที่ Desktop shortcut: `Sugarcane Weighbridge`
- หรือ Start Menu > `Sugarcane Weighbridge System`

## วิธีที่ 2: ติดตั้งแบบ Portable (ไม่ต้องติดตั้ง)

### 1. ดาวน์โหลด
- ดาวน์โหลดไฟล์ที่ extract แล้ว
- มีโครงสร้างดังนี้:
```
SugarcaneWeighbridge/
├── SugarcaneWeighbridge.exe
├── EmployeeGUI.exe
├── config/
├── frontend/
├── data/
├── logs/
└── readme.md
```

### 2. ใช้งาน
1. Extract ไฟล์ไปยังโฟลเดอร์ที่ต้องการ (เช่น `C:\SugarcaneWeighbridge`)
2. Double-click `SugarcaneWeighbridge.exe` เพื่อรัน server
3. Double-click `EmployeeGUI.exe` เพื่อรัน GUI
4. เปิด browser ที่ `http://localhost:8000` สำหรับ owner dashboard

## Configuration

### 1. แก้ไขการตั้งค่า Hardware

แก้ไขไฟล์ `config/settings.yaml`:

```yaml
hardware:
  serial_port:
    port: 'COM1'  # เปลี่ยนเป็น COM port ที่ใช้ (COM1, COM2, COM3, etc.)
    baudrate: 9600
  
  camera:
    device_index: 0  # 0 = built-in camera, 1 = external camera
  
  esp32:
    ip_address: '192.168.1.100'  # เปลี่ยนเป็น IP ของ ESP32
```

### 2. ตรวจสอบ COM Port

1. เปิด Device Manager (Win + X > Device Manager)
2. ดูที่ "Ports (COM & LPT)"
3. ดู COM port ของ Weight Indicator (เช่น COM3, COM4)
4. แก้ไข port ใน config file

### 3. ตรวจสอบ Camera

1. เปิด Camera app ใน Windows
2. ตรวจสอบว่า camera ทำงานได้
3. ถ้ามีหลาย camera ลองเปลี่ยน `device_index` ใน config

## การใช้งาน

### รัน Server (Backend)

```batch
# Double-click
SugarcaneWeighbridge.exe

# หรือใช้ Command Prompt
cd C:\SugarcaneWeighbridge
SugarcaneWeighbridge.exe
```

Server จะรันที่ `http://localhost:8000`

### รัน GUI (Employee Interface)

```batch
# Double-click
EmployeeGUI.exe

# หรือใช้ Command Prompt
cd C:\SugarcaneWeighbridge
EmployeeGUI.exe
```

### Owner Dashboard (Web Browser)

1. เปิด Web Browser (Chrome, Edge, Firefox)
2. ไปที่: `http://localhost:8000`
3. จะเห็น real-time monitoring dashboard

## Troubleshooting

### ปัญหา: Server ไม่เริ่มทำงาน

**วิธีแก้**:
1. ตรวจสอบว่า port 8000 ยังว่างอยู่
2. ตรวจสอบว่าไม่มี firewall block
3. ดู error logs ใน `logs/errors.log`

### ปัญหา: COM Port ไม่เจอ

**วิธีแก้**:
1. ตรวจสอบ Device Manager
2. ตรวจสอบว่า driver ติดตั้งแล้ว
3. ลอง unplug และ plug ใหม่
4. เปลี่ยน COM port ใน config

### ปัญหา: Camera ไม่ทำงาน

**วิธีแก้**:
1. ตรวจสอบ Camera permission ใน Windows Settings
2. ตรวจสอบว่า camera ไม่ถูกใช้โดยโปรแกรมอื่น
3. ลองเปลี่ยน `device_index` ใน config

### ปัญหา: "Missing DLL" error

**วิธีแก้**:
1. ติดตั้ง Visual C++ Redistributable:
   - ดาวน์โหลดจาก: https://aka.ms/vs/17/release/vc_redist.x64.exe
   - ติดตั้งและ restart computer

### ปัญหา: GUI ไม่เปิด

**วิธีแก้**:
1. ตรวจสอบว่า tkinter ทำงานได้ (ควรมีใน executable แล้ว)
2. ดู error logs
3. ลองรันด้วย Command Prompt เพื่อดู error message

## ไฟล์ที่สำคัญ

- `SugarcaneWeighbridge.exe` - Main server application
- `EmployeeGUI.exe` - GUI for employees
- `config/settings.yaml` - Configuration file
- `data/local.db` - Local database
- `logs/` - Log files
- `captures/` - Captured license plate images

## การอัปเดต

1. Backup `config/settings.yaml` และ `data/local.db`
2. ติดตั้งเวอร์ชันใหม่
3. Restore backup files
4. Restart applications

## Uninstall

### ถ้าใช้ Installer:
1. Control Panel > Programs and Features
2. เลือก "Sugarcane Weighbridge System"
3. คลิก "Uninstall"

### ถ้าใช้ Portable:
1. Delete โฟลเดอร์ทั้งหมด
2. ลบ shortcuts (ถ้ามี)

## Support

- ดูที่ `readme.md` สำหรับ user guide
- ดูที่ `QUICK_START.md` สำหรับ quick start
- ตรวจสอบ `logs/` สำหรับ error details

## System Requirements

- Windows 10/11 (64-bit)
- 4GB RAM minimum (8GB recommended)
- 500MB disk space
- Network connection (for cloud sync)
- COM port (for weight indicator)
- USB Camera (for license plate recognition)
- ESP32 WiFi module (for traffic light/barrier control)

## Notes

- Server ต้องรันก่อนใช้ GUI หรือ Web Dashboard
- Database จะถูกสร้างอัตโนมัติใน `data/local.db`
- Logs จะถูกเก็บใน `logs/` folder
- License plate images จะถูกเก็บใน `captures/` folder

