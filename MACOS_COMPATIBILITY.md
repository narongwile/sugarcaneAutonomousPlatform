# macOS Compatibility Guide
## คู่มือความเข้ากันได้กับ macOS Ventura 13.7.8

## ✅ รองรับแล้ว

ระบบได้รับการปรับปรุงให้รองรับ **macOS Ventura 13.7.8** และเวอร์ชันใหม่กว่า

## การติดตั้ง

### 1. Prerequisites

```bash
# ตรวจสอบ Python version (ต้อง 3.8 ขึ้นไป)
python3 --version

# ติดตั้ง Homebrew (ถ้ายังไม่มี)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# ติดตั้ง Python และ dependencies
brew install python3
```

### 2. ติดตั้ง Dependencies

```bash
# Install Python packages
pip3 install -r requirements.txt

# สำหรับ macOS อาจต้องติดตั้ง tkinter แยก (ถ้ายังไม่มี)
# Python 3.9+ จาก Homebrew มักรวม tkinter อยู่แล้ว
# ถ้าใช้ Python จาก python.org installer tkinter มักมีอยู่แล้ว

# Check tkinter availability
python3 -c "import tkinter; print('tkinter OK')"
```

### 3. ติดตั้ง Hardware Dependencies

#### สำหรับ Serial Port (Weight Indicator)
```bash
# macOS มักมี driver USB-to-Serial อยู่แล้ว
# แต่บาง adapter อาจต้อง driver เพิ่ม:
# - FTDI: https://ftdichip.com/drivers/vcp-drivers/
# - CH340: https://github.com/adrianmihalko/ch340g-ch34g-ch34x-mac-os-x-driver
# - CP210x: https://www.silabs.com/developers/usb-to-uart-bridge-vcp-drivers

# ตรวจสอบ Serial Port ที่มี
ls -la /dev/tty.*
ls -la /dev/cu.*
```

#### สำหรับ Camera (OCR)
```bash
# OpenCV และ PaddleOCR ควรทำงานได้โดยตรง
# ถ้ามีปัญหา ให้ลอง:
pip3 install --upgrade opencv-python-headless
```

## การตั้งค่า

### 1. Serial Port Configuration

แก้ไขไฟล์ `config/settings.yaml`:

```yaml
hardware:
  serial_port:
    # สำหรับ macOS ใช้รูปแบบ:
    port: '/dev/tty.usbserial-0001'  # หรือ '/dev/cu.usbserial-0001'
    # หรือใช้ auto_detect: true เพื่อให้ระบบหาเอง
    auto_detect: true
    baudrate: 9600
    timeout: 1
```

### 2. Camera Configuration

```yaml
hardware:
  camera:
    device_index: 0  # ปกติ 0 สำหรับ built-in camera, 1 สำหรับ external
    resolution_width: 1280
    resolution_height: 720
    fps: 30
```

### 3. Permission Settings

macOS อาจต้องการ permissions:

1. **Camera Permission**:
   - System Preferences → Security & Privacy → Camera
   - อนุญาตให้ Terminal หรือ Python

2. **USB Device Permission**:
   - บาง USB-to-Serial adapter อาจต้องการ permission
   - ตรวจสอบใน System Preferences → Security & Privacy

## การรันระบบ

### Backend Server

```bash
python3 main.py
```

หรือ

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Employee GUI

```bash
python3 gui/employee_gui.py
```

**หมายเหตุ**: หากเจอ error เกี่ยวกับ macOS version check:
- ตรวจสอบว่าใช้ Python 3.8 ขึ้นไป
- ตรวจสอบว่า tkinter ติดตั้งถูกต้อง
- ถ้ายังมีปัญหา ลองรันด้วย:
  ```bash
  export PYTHON_SKIP_VERSION_CHECK=1
  python3 gui/employee_gui.py
  ```

## Troubleshooting

### ปัญหา: GUI ไม่เปิด (tkinter error)

**สาเหตุที่เป็นไปได้:**
- tkinter ไม่ติดตั้ง
- Python version ไม่รองรับ
- macOS version check error

**วิธีแก้ไข:**
```bash
# ตรวจสอบ tkinter
python3 -c "import tkinter; print('OK')"

# ถ้า error ให้ติดตั้ง Python ใหม่
brew install python3

# หรือใช้ Python จาก python.org installer
# ที่รวม tkinter มาให้แล้ว
```

### ปัญหา: Serial Port ไม่เจอ

**วิธีแก้ไข:**
1. ตรวจสอบ USB cable เชื่อมต่อถูกต้อง
2. ตรวจสอบ Serial Port:
   ```bash
   ls -la /dev/tty.* | grep -i usb
   ls -la /dev/cu.* | grep -i usb
   ```
3. ใช้ port ที่ขึ้นต้นด้วย `/dev/tty.` สำหรับ serial communication
4. ใช้ port ที่ขึ้นต้นด้วย `/dev/cu.` สำหรับ call-out devices

### ปัญหา: Camera ไม่ทำงาน

**วิธีแก้ไข:**
1. ตรวจสอบ Camera Permission ใน System Preferences
2. ตรวจสอบว่า camera ถูกใช้งานโดยแอปอื่นหรือไม่
3. ลองเปลี่ยน `device_index` ใน config
4. ทดสอบ camera:
   ```python
   import cv2
   cap = cv2.VideoCapture(0)
   ret, frame = cap.read()
   print(f"Camera working: {ret}")
   cap.release()
   ```

### ปัญหา: "macOS 13 (1307) or later required"

**วิธีแก้ไข:**
ปัญหานี้มักเกิดจาก version check ที่เข้มงวดเกินไป เราได้แก้ไขแล้วโดย:

1. **Bypass version check**:
   ```bash
   export PYTHON_SKIP_VERSION_CHECK=1
   python3 gui/employee_gui.py
   ```

2. **Update code**:
   - เราได้เพิ่ม platform detection และ compatibility fixes
   - GUI จะตรวจสอบและ bypass version check อัตโนมัติ

3. **Use system Python**:
   บางครั้ง Python จาก Homebrew อาจมีปัญหากับ tkinter
   ลองใช้ Python จาก python.org installer แทน

## Platform-Specific Notes

### Serial Port Paths

- **Windows**: `COM1`, `COM2`, etc.
- **macOS**: `/dev/tty.usbserial-*`, `/dev/cu.usbserial-*`
- **Linux**: `/dev/ttyUSB0`, `/dev/ttyACM0`, etc.

### Camera Index

- **Built-in camera**: Usually `0`
- **External USB camera**: Usually `1` or higher
- ใช้ `cv2.VideoCapture(index)` เพื่อทดสอบ

### File Paths

- เราใช้ `os.path.expanduser('~')` สำหรับ home directory
- บน macOS: `~/Library/Application Support/SugarcaneWeighbridge`
- Data directory จะถูกสร้างอัตโนมัติ

## Testing

### Test Serial Port

```bash
python3 test_hardware.py
# เลือก "serial" test
# ใส่ serial port เช่น: /dev/tty.usbserial-0001
```

### Test Camera

```python
import cv2
cap = cv2.VideoCapture(0)
if cap.isOpened():
    print("Camera OK")
    ret, frame = cap.read()
    if ret:
        print("Can capture frames")
cap.release()
```

### Test GUI

```bash
python3 gui/employee_gui.py
# GUI ควรเปิดขึ้นมาโดยไม่มี error
```

## Known Issues & Workarounds

1. **WebSocket on macOS**:
   - บางครั้ง WebSocket อาจมีปัญหา
   - GUI จะ fallback ไปใช้ API polling อัตโนมัติ

2. **tkinter font rendering**:
   - บางครั้งฟอนต์ไทยอาจแสดงไม่สวย
   - สามารถปรับ font ใน GUI code ได้

3. **OpenCV camera**:
   - บางครั้ง OpenCV อาจไม่เจอ camera
   - ลองใช้ `cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)` สำหรับ macOS

## Support

หากเจอปัญหาเพิ่มเติม:
1. ตรวจสอบ log files ใน `logs/`
2. ตรวจสอบ error messages
3. ดูที่ `ANALYSIS_AND_IMPROVEMENTS.md` สำหรับรายละเอียดเพิ่มเติม

## Summary

✅ **macOS Ventura 13.7.8** รองรับแล้ว
✅ GUI application รองรับแล้ว
✅ Serial port auto-detection รองรับแล้ว
✅ Camera OCR รองรับแล้ว
✅ Cross-platform compatibility เพิ่มแล้ว

ระบบพร้อมใช้งานบน macOS แล้ว!

