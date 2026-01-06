# Build Instructions for Windows Executable
## วิธีสร้างไฟล์ .exe สำหรับ Windows

## Prerequisites

### บน Windows

1. **Python 3.8+** (64-bit recommended)
   - Download: https://www.python.org/downloads/
   - ✅ Check "Add Python to PATH" during installation

2. **Visual C++ Redistributable** (for dependencies)
   - Download: https://aka.ms/vs/17/release/vc_redist.x64.exe

3. **Git** (optional, for cloning repository)
   - Download: https://git-scm.com/download/win

## Step 1: Install Dependencies

```batch
# Open Command Prompt or PowerShell in project directory
cd C:\path\to\sugarcaneAutonomousPlatform

# Install build dependencies
pip install -r requirements_build.txt

# Or install PyInstaller manually
pip install pyinstaller
```

## Step 2: Build Executables

### Option A: ใช้ Batch Script (ง่ายที่สุด)

```batch
# Double-click หรือรันใน Command Prompt
build_windows_simple.bat
```

### Option B: ใช้ Python Script

```batch
python build_windows.py
```

### Option C: Build แบบ Manual

```batch
# Build main server
pyinstaller --clean --noconfirm SugarcaneWeighbridge.spec

# Build GUI
pyinstaller --clean --noconfirm EmployeeGUI.spec
```

## Step 3: ตรวจสอบผลลัพธ์

หลัง build เสร็จ จะได้ไฟล์ใน folder `dist/`:

```
dist/
├── SugarcaneWeighbridge.exe    # Main server (~50-100MB)
└── EmployeeGUI.exe              # GUI application (~20-30MB)
```

## Step 4: สร้าง Installer (Optional)

### ใช้ NSIS (Nullsoft Scriptable Install System)

1. **Download NSIS**: https://nsis.sourceforge.io/Download
2. **Install NSIS**
3. **Compile installer script**:
   ```batch
   makensis installer.nsi
   ```
4. **Output**: `SugarcaneWeighbridge_Setup.exe`

### ใช้ Inno Setup (Alternative)

1. Download: https://jrsoftware.org/isdl.php
2. Use `installer.iss` script (if created)
3. Compile with Inno Setup Compiler

## Step 5: Packaging for Distribution

### สำหรับ Portable Distribution

1. สร้างโฟลเดอร์ใหม่:
   ```
   SugarcaneWeighbridge_Portable/
   ├── SugarcaneWeighbridge.exe
   ├── EmployeeGUI.exe
   ├── config/
   │   └── settings.yaml
   ├── frontend/
   ├── data/          (จะถูกสร้างอัตโนมัติ)
   ├── logs/          (จะถูกสร้างอัตโนมัติ)
   ├── captures/      (จะถูกสร้างอัตโนมัติ)
   ├── readme.md
   └── QUICK_START.md
   ```

2. Zip หรือสร้าง installer

### สำหรับ Full Installer

1. ใช้ NSIS หรือ Inno Setup
2. รวมทุกไฟล์ที่จำเป็น
3. สร้าง shortcuts
4. เพิ่ม uninstaller

## Troubleshooting Build

### ปัญหา: "Module not found"

**วิธีแก้**:
```batch
# เพิ่ม hidden import ใน spec file
# หรือใช้ --hidden-import flag

pyinstaller --hidden-import=<module_name> SugarcaneWeighbridge.spec
```

### ปัญหา: "Missing DLL"

**วิธีแก้**:
1. ติดตั้ง Visual C++ Redistributable
2. ตรวจสอบว่า Python 64-bit ตรงกับ system

### ปัญหา: Executable ใหญ่เกินไป

**วิธีแก้**:
- ใช้ `--onedir` แทน `--onefile`:
  ```batch
  pyinstaller --onedir SugarcaneWeighbridge.spec
  ```
- หรือใช้ UPX compression (อัปเดตใน spec file)

### ปัญหา: tkinter ไม่ทำงาน

**วิธีแก้**:
- ตรวจสอบว่า Python ติดตั้ง tkinter แล้ว
- Windows Python มักมี tkinter อยู่แล้ว
- เพิ่ม `--hidden-import tkinter` ใน spec file

## Build Options

### One-file vs One-directory

**One-file** (`--onefile`):
- ✅ ง่ายต่อการแจกจ่าย (1 ไฟล์)
- ❌ ใหญ่กว่า, ช้ากว่า (extract ทุกครั้งที่รัน)

**One-directory** (`--onedir`):
- ✅ เร็วกว่า, ดีสำหรับ development
- ❌ หลายไฟล์

### Console vs Windowed

**Console** (`console=True`):
- แสดง console window
- เหมาะสำหรับ server (ดู logs)

**Windowed** (`console=False`):
- ไม่มี console window
- เหมาะสำหรับ GUI application

## Testing After Build

1. **Test Server**:
   ```batch
   cd dist
   SugarcaneWeighbridge.exe
   # ควรรันได้และไม่มี error
   ```

2. **Test GUI**:
   ```batch
   cd dist
   EmployeeGUI.exe
   # GUI ควรเปิดขึ้นมา
   ```

3. **Test Web Interface**:
   - Start server
   - เปิด browser: http://localhost:8000
   - ตรวจสอบว่า dashboard แสดงผล

## Distribution Checklist

- [ ] Build server executable
- [ ] Build GUI executable
- [ ] Test both executables
- [ ] Include config files
- [ ] Include frontend files
- [ ] Create installation script/installer
- [ ] Create user documentation
- [ ] Test installation on clean Windows machine
- [ ] Create shortcuts (desktop, start menu)
- [ ] Add uninstaller (if using installer)

## File Sizes (Expected)

- `SugarcaneWeighbridge.exe`: ~50-150 MB
- `EmployeeGUI.exe`: ~20-50 MB
- Total with dependencies: ~200-300 MB

## Advanced: Code Signing

สำหรับ production distribution:

1. รับ code signing certificate
2. ใช้ `signtool.exe` หรือ `osslsigncode`
3. Sign executables ก่อน distribution

```batch
signtool sign /f certificate.pfx /p password /t http://timestamp.server SugarcaneWeighbridge.exe
```

## Notes

- Build บน Windows จะได้ผลลัพธ์ที่ดีที่สุด
- ถ้า build บน Linux/Mac อาจมีปัญหา compatibility
- ใช้ Python virtual environment เพื่อความสะอาด
- Backup config files ก่อน build
- Test บน Windows ที่ clean เพื่อตรวจสอบ dependencies

## Support

- PyInstaller docs: https://pyinstaller.org/
- NSIS docs: https://nsis.sourceforge.io/Docs/
- ถ้ามีปัญหา ตรวจสอบ `build/` folder สำหรับ error logs

