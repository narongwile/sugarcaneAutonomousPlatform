# Thai License Plate OCR Improvements
## การปรับปรุงระบบ OCR สำหรับป้ายทะเบียนรถบรรทุกภาษาไทย

## สรุปการปรับปรุง

ได้ปรับปรุงระบบ OCR สำหรับการอ่านป้ายทะเบียนรถบรรทุกภาษาไทยให้มีประสิทธิภาพและความแม่นยำสูงขึ้น

## ฟีเจอร์หลัก

### 1. รองรับภาษาไทยเต็มรูปแบบ ✅
- ใช้ **PaddleOCR** รองรับภาษาไทย (`lang='th'`)
- รองรับตัวอักษรไทยทั้งหมด (ก-ฮ)
- รองรับภาษาอังกฤษสำหรับป้ายต่างประเทศ

### 2. รูปแบบป้ายทะเบียนที่รองรับ

#### ป้ายรถส่วนบุคคล
- รูปแบบ: `1กข-1234`, `12กข-3456`
- ตัวอย่าง: `1กข-1234`, `45กข-6789`

#### ป้ายรถบรรทุก
- รูปแบบ: `กข-1234`, `กขข-1234`
- ตัวอย่าง: `กข-5678`, `กขข-9012`

#### ป้ายรถราชการ
- รูปแบบ: `อ-1234`
- ตัวอย่าง: `อ-1234`

#### ป้ายรถต่างประเทศ
- รูปแบบ: `A-1234`, `AB-1234`
- ตัวอย่าง: `A-1234`, `AB-5678`

### 3. การประมวลผลภาพขั้นสูง

#### Plate Region Detection
- ตรวจจับพื้นที่ป้ายทะเบียนอัตโนมัติ
- ใช้ Contour Detection หาขอบเขต
- กรองตาม Aspect Ratio (2-5:1) สำหรับป้ายสี่เหลี่ยมผืนผ้า

#### Image Preprocessing
- **CLAHE** (Contrast Limited Adaptive Histogram Equalization) - ปรับความคมชัด
- **Denoising** - ลบสัญญาณรบกวน
- **Sharpening** - เพิ่มความคมชัดของตัวอักษร
- **Contrast Adjustment** - ปรับความสว่างและความแตกต่าง

#### Multiple Capture Attempts
- พยายามถ่ายภาพหลายครั้ง (default: 3 ครั้ง)
- เลือกผลลัพธ์ที่ดีที่สุดตาม Confidence Score
- หยุดทันทีเมื่อได้ผลลัพธ์ที่ดี (confidence >= 0.8)

### 4. Pattern Matching ฉลาด

- ใช้ Regular Expressions รองรับรูปแบบป้ายทะเบียนไทยหลายรูปแบบ
- คำนวณ Confidence Score สำหรับแต่ละ pattern
- จัดรูปแบบป้ายทะเบียนให้เป็นมาตรฐาน (เพิ่มขีดคั่นอัตโนมัติ)

### 5. การบันทึกและตรวจสอบ

- บันทึกภาพที่ถ่ายพร้อม annotation (ป้ายทะเบียน + confidence)
- บันทึก timestamp และ metadata
- เก็บไว้ในโฟลเดอร์ `captures/` สำหรับการตรวจสอบภายหลัง

## โครงสร้างโค้ด

### Class: LicensePlateRecognizer

```python
class LicensePlateRecognizer:
    def __init__(self, camera_index=0, enable_thai=True, enable_english=True)
    async def initialize()
    async def capture_and_recognize(attempts: int = 3) -> Dict
    def detect_plate_region(image: np.ndarray) -> Optional[np.ndarray]
    def preprocess_image(image: np.ndarray) -> np.ndarray
    def extract_plate_number(ocr_result: List) -> Dict[str, Any]
    def format_plate_number(plate: str) -> str
    def save_capture(image: np.ndarray, plate_number: str, confidence: float) -> str
```

### Return Format

```python
{
    'plate_number': '1กข-1234',      # ป้ายทะเบียนที่อ่านได้
    'confidence': 0.95,               # ความมั่นใจ (0.0-1.0)
    'attempt': 1,                     # ครั้งที่ได้ผลลัพธ์
    'raw_text': '...',                # ข้อความดิบจาก OCR
    'pattern_matched': '...',         # Pattern ที่ matched
    'image_path': 'captures/...',     # Path ของภาพที่บันทึก
    'timestamp': '2024-01-01T12:00:00' # เวลา
}
```

## การใช้งาน

### Basic Usage

```python
from hardware.camera_ocr import LicensePlateRecognizer

# Initialize
recognizer = LicensePlateRecognizer(camera_index=0, enable_thai=True)
await recognizer.initialize()

# Capture and recognize
result = await recognizer.capture_and_recognize(attempts=3)

if result and result['confidence'] > 0.7:
    plate_number = result['plate_number']
    print(f"Detected: {plate_number} (confidence: {result['confidence']:.2f})")
```

### Integration with State Machine

```python
# In weighing_state_machine.py
plate_data = await self.camera_ocr.capture_and_recognize(attempts=3)
if plate_data:
    plate_number = plate_data.get('plate_number', '')
    confidence = plate_data.get('confidence', 0.0)
    # Process plate number...
```

## การปรับแต่ง

### Configuration Options

1. **Camera Settings**
   - Resolution: 1280x720 (ปรับได้ใน `initialize()`)
   - FPS: 30

2. **OCR Settings**
   - Language: `'th'` (Thai) หรือ `'en'` (English)
   - Use GPU: `False` (เปลี่ยนเป็น `True` ถ้ามี GPU)
   - Angle Classification: `True`

3. **Capture Settings**
   - Attempts: 3 (ปรับได้ใน `capture_and_recognize()`)
   - Confidence Threshold: 0.8 (หยุดทันทีถ้าได้ >= 0.8)

### Customization

```python
# เพิ่ม Pattern ใหม่
recognizer.thai_plate_patterns.append(r'[ก-ฮ]{3}\d{5}')

# ปรับ Image Preprocessing
# แก้ไขใน method preprocess_image()

# ปรับ Plate Detection
# แก้ไขใน method detect_plate_region()
```

## Performance Tips

1. **GPU Acceleration**
   - เปลี่ยน `use_gpu=True` ใน PaddleOCR initialization
   - ต้องการ CUDA และ cuDNN

2. **Optimize Image Size**
   - ปรับ resolution ตามความต้องการ
   - Resolution สูง = ช้ากว่าแต่แม่นยำกว่า

3. **Region Detection**
   - ถ้าป้ายอยู่ในตำแหน่งคงที่ ใช้ `detect_plate_region()` จะเร็วขึ้น
   - ถ้าไม่แน่ใจ ตัด ROI ด้วย ROI manual

## Troubleshooting

### ปัญหา: อ่านป้ายทะเบียนไม่ถูกต้อง

**สาเหตุที่เป็นไปได้:**
1. แสงไม่เพียงพอ
2. กล้องโฟกัสไม่ชัด
3. มุมกล้องไม่เหมาะสม
4. ป้ายทะเบียนเสียหาย/เลอะ

**วิธีแก้ไข:**
- ปรับแสงสว่าง
- เช็ดเลนส์กล้อง
- ปรับตำแหน่งกล้อง
- ใช้ manual plate entry เป็นทางเลือก

### ปัญหา: Confidence ต่ำ

**วิธีปรับปรุง:**
1. เพิ่มจำนวน attempts
2. ปรับ Image Preprocessing parameters
3. ตรวจสอบคุณภาพภาพ
4. ปรับตำแหน่งกล้อง

### ปัญหา: ไม่เจอป้ายทะเบียน

**วิธีแก้ไข:**
1. ตรวจสอบว่า Plate Region Detection ทำงานถูกต้อง
2. ลองใช้ Full Frame OCR แทน
3. ปรับ Contour Detection parameters

## Testing

### Test Thai License Plates

```python
# Test patterns
test_plates = [
    '1กข-1234',    # รถส่วนบุคคล
    'กข-5678',     # รถบรรทุก
    'อ-9012',      # รถราชการ
    'A-3456'       # รถต่างประเทศ
]

# Test recognition
for plate in test_plates:
    # สร้าง test image หรือใช้ sample image
    result = await recognizer.capture_and_recognize()
    print(f"Expected: {plate}, Got: {result['plate_number']}")
```

## Dependencies

```
paddleocr>=2.7.0      # OCR engine
opencv-python>=4.8.0  # Image processing
numpy>=1.24.0         # Array operations
```

## อนาคต

### Planned Improvements

1. **Deep Learning Model**
   - Train custom Thai license plate recognition model
   - Better accuracy for specific conditions

2. **Multi-angle Detection**
   - Detect plates from multiple angles
   - 3D pose estimation

3. **Real-time Video Processing**
   - Process video stream in real-time
   - Frame buffering and selection

4. **Confidence Calibration**
   - Machine learning-based confidence scoring
   - Adaptive thresholds

## สรุป

ระบบ OCR ภาษาไทยได้รับการปรับปรุงให้:
- ✅ รองรับป้ายทะเบียนไทยเต็มรูปแบบ
- ✅ มีความแม่นยำสูงขึ้น
- ✅ ประมวลผลภาพขั้นสูง
- ✅ Multiple attempts สำหรับความน่าเชื่อถือ
- ✅ Pattern matching ฉลาด
- ✅ บันทึกและตรวจสอบได้

พร้อมใช้งานในระบบลานชั่งอ้อยอัตโนมัติ!

