# Build Instructions for macOS Application (.app)
## วิธีสร้าง Application (.app) สำหรับ macOS

ไฟล์ `.exe` สำหรับ Windows เท่านั้น สำหรับ macOS เราจะสร้างเป็น Application Bundle (`.app`) โดยใช้ `py2app`

## Prerequisites

### บน macOS

1.  **Python 3.8+**
    *   แนะนำให้ติดตั้งผ่าน Homebrew: `brew install python3`

2.  **Xcode Command Line Tools**
    ```bash
    xcode-select --install
    ```

## Step 1: Install Dependencies

เปิด Terminal ในโฟลเดอร์โปรเจกต์:

```bash
# ติดตั้ง build dependencies (py2app)
pip3 install -r requirements_build_macos.txt
```

ไฟล์ `requirements_build_macos.txt` จะติดตั้ง `py2app` และ dependencies ทั้งหมดจาก `requirements.txt`

## Step 2: Build the Applications

ใช้สคริปต์ `build_macos.sh` ที่เตรียมไว้ให้:

```bash
./build_macos.sh
```

สคริปต์นี้จะทำขั้นตอนต่อไปนี้โดยอัตโนมัติ:
1.  ติดตั้ง dependencies ที่จำเป็น
2.  รัน `py2app` เพื่อสร้าง `SugarcaneWeighbridgeServer.app` (แอปสำหรับรัน server)
3.  รัน `py2app` เพื่อสร้าง `EmployeeGUI.app` (แอป GUI สำหรับพนักงาน)

## Step 3: ตรวจสอบผลลัพธ์

หลัง build เสร็จ จะได้ Application Bundles ในโฟลเดอร์ `dist/`:

```
dist/
├── SugarcaneWeighbridgeServer.app  (แอป Console สำหรับรัน Server)
└── EmployeeGUI.app                 (แอป GUI สำหรับพนักงาน)
```

## Step 4: Run the Applications

### รัน Server

```bash
# วิธีที่ 1: Double-click ที่ SugarcaneWeighbridgeServer.app
# จะมีหน้าต่าง Terminal เปิดขึ้นมาเพื่อแสดง logs

# วิธีที่ 2: รันผ่าน Terminal
open dist/SugarcaneWeighbridgeServer.app
```

Server จะเริ่มทำงานที่ `http://localhost:8000`

### รัน GUI

```bash
# Double-click ที่ EmployeeGUI.app
```

แอปพลิเคชัน GUI จะเปิดขึ้นมา

## การแจกจ่าย (Distribution)

คุณสามารถ zip โฟลเดอร์ `dist/` เพื่อส่งให้ผู้ใช้อื่นได้:

```bash
zip -r SugarcaneApps_macOS.zip dist/
```

ผู้ใช้สามารถลาก `.app` ไปไว้ในโฟลเดอร์ `Applications` ได้เลย

## Troubleshooting

### ปัญหา: "Module not found"

**วิธีแก้**:
*   เพิ่มชื่อ module ที่ขาดไปใน `PACKAGES` list ในไฟล์ `setup_server.py` หรือ `setup_gui.py`
*   จากนั้นรัน `./build_macos.sh` อีกครั้ง

### ปัญหา: แอปเปิดแล้วปิดทันที (Crashes)

**วิธีแก้**:
*   ลองรันแอปจาก Terminal เพื่อดู error message:
    ```bash
    ./dist/SugarcaneWeighbridgeServer.app/Contents/MacOS/SugarcaneWeighbridgeServer
    ./dist/EmployeeGUI.app/Contents/MacOS/EmployeeGUI
    ```
*   ตรวจสอบว่าไฟล์ข้อมูล (data files) ถูก include ครบถ้วนใน `DATA_FILES` ของ `setup.py`

### ปัญหา: Permission Denied

**วิธีแก้**:
*   macOS อาจบล็อกแอปจาก "unidentified developers"
*   ไปที่ `System Settings` > `Privacy & Security` แล้วกด "Open Anyway"
*   หรือคลิกขวาที่แอปแล้วเลือก "Open"

## สรุปไฟล์ที่เกี่ยวข้อง

-   `requirements_build_macos.txt`: Dependencies สำหรับ build บน macOS
-   `setup_server.py`: Configuration สำหรับ build server app
-   `setup_gui.py`: Configuration สำหรับ build GUI app
-   `build_macos.sh`: สคริปต์สำหรับ automate การ build
-   `BUILD_MACOS.md`: เอกสารนี้

ทุกอย่างพร้อมสำหรับการ build บน macOS แล้ว!
