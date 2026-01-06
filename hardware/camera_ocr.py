# hardware/camera_ocr.py
"""
Thai License Plate Recognition Module using EasyOCR
รองรับการอ่านป้ายทะเบียนรถบรรทุกภาษาไทย - ประมวลผลเร็ว
"""
import cv2
import numpy as np
import asyncio
import re
import logging
import threading
import time
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, Any, Tuple, List, Callable

# Try to import EasyOCR
try:
    import easyocr
    EASYOCR_AVAILABLE = True
except ImportError:
    EASYOCR_AVAILABLE = False

logger = logging.getLogger(__name__)

class LicensePlateRecognizer:
    """
    Thai License Plate OCR Recognizer using EasyOCR
    รองรับรูปแบบป้ายทะเบียนไทย - ประมวลผลแบบ Real-time
    """
    def __init__(self, camera_index=0, enable_thai=True, enable_english=True):
        self.camera_index = camera_index
        self.cap = None
        self.last_detected_plate = None
        self.is_running = False
        self.detection_thread = None
        
        # Rate limiting - ป้องกันการส่งซ้ำ
        self.last_broadcast_time = 0
        self.last_broadcast_plate = ""
        self.broadcast_cooldown = 3.0  # วินาที
        
        # Callback for real-time OCR results (will be set by main.py)
        self.on_plate_detected: Optional[Callable[[Dict], None]] = None
        
        # Lazy loading for EasyOCR - don't load at startup
        self.ocr = None
        self.ocr_loaded = False
        self.enable_thai = enable_thai
        self.enable_english = enable_english
        logger.info("LicensePlateRecognizer initialized (EasyOCR will load on first use)")
        
        # Thai license plate patterns
        self.thai_plate_patterns = [
            # รถส่วนบุคคล: ตัวเลข 1-2 หลัก + ตัวอักษรไทย 2 ตัว + ขีด + ตัวเลข 4 หลัก
            r'[0-9]{1,2}[ก-ฮ]{2}[-\s]?\d{4}',
            # รถบรรทุก: ตัวอักษรไทย 2-3 ตัว + ขีด + ตัวเลข 4 หลัก
            r'[ก-ฮ]{2,3}[-\s]?\d{4}',
            # รถราชการ: อ + ขีด + ตัวเลข 4 หลัก
            r'[อ]{1}[-\s]?\d{4}',
            # รถต่างประเทศ: ตัวอักษรอังกฤษ + ขีด + ตัวเลข
            r'[A-Z]{1,3}[-\s]?\d{4}',
            # ไม่มีขีด: ตัวเลข + ตัวอักษรไทย + ตัวเลข
            r'[0-9]{1,2}[ก-ฮ]{2,3}\d{4}',
        ]
        
        # Image save directory
        self.image_save_dir = Path('captures')
        self.image_save_dir.mkdir(exist_ok=True)
    
    def _get_ocr(self):
        """
        Lazy load EasyOCR - only loads on first use
        ทำให้ server start เร็วขึ้นมาก
        """
        if self.ocr is not None:
            return self.ocr
        
        if self.ocr_loaded:
            return None  # Already tried and failed
            
        self.ocr_loaded = True
        
        if not EASYOCR_AVAILABLE:
            logger.warning("EasyOCR not available - run: pip install easyocr")
            return None
        
        try:
            logger.info("🔄 Loading EasyOCR models (first use)...")
            start_time = time.time()
            
            langs = ['th'] if self.enable_thai else ['en']
            self.ocr = easyocr.Reader(
                langs,
                gpu=False,
                model_storage_directory='/tmp/easyocr_models',
                download_enabled=True
            )
            
            elapsed = time.time() - start_time
            logger.info(f"✅ EasyOCR loaded in {elapsed:.1f}s with languages: {langs}")
            return self.ocr
            
        except Exception as e:
            logger.error(f"❌ EasyOCR initialization failed: {e}")
            self.ocr = None
            return None
    
    def start_continuous_detection(self, interval: float = 2.0):
        """
        Start continuous license plate detection in background thread
        เริ่มการตรวจจับป้ายทะเบียนแบบต่อเนื่องใน background
        """
        if self.is_running:
            logger.warning("Continuous detection already running")
            return
        
        self.is_running = True
        self.detection_thread = threading.Thread(
            target=self._detection_loop,
            args=(interval,),
            daemon=True
        )
        self.detection_thread.start()
        logger.info(f"🔄 Started continuous plate detection (interval: {interval}s)")
    
    def stop_continuous_detection(self):
        """Stop continuous detection"""
        self.is_running = False
        if self.detection_thread:
            self.detection_thread.join(timeout=2.0)
            self.detection_thread = None
        logger.info("⏹ Stopped continuous plate detection")
    
    def _detection_loop(self, interval: float):
        """Background detection loop"""
        while self.is_running:
            try:
                ocr = self._get_ocr()  # Lazy load OCR
                if self.cap and self.cap.isOpened() and ocr:
                    ret, frame = self.cap.read()
                    if ret and frame is not None:
                        # Quick OCR on scaled down image
                        small = cv2.resize(frame, (640, 360))
                        result = ocr.readtext(small, detail=1, paragraph=False)
                        
                        if result:
                            plate_data = self.extract_plate_from_easyocr(result)
                            plate = plate_data.get('plate', '')
                            conf = plate_data.get('confidence', 0.0)
                            
                            if plate and conf >= 0.5:
                                current_time = time.time()
                                # Rate limiting
                                if (plate != self.last_broadcast_plate or 
                                    current_time - self.last_broadcast_time > self.broadcast_cooldown):
                                    
                                    if self.on_plate_detected:
                                        self.on_plate_detected({
                                            'type': 'plate_detected',
                                            'plate_number': plate,
                                            'confidence': conf
                                        })
                                        self.last_broadcast_plate = plate
                                        self.last_broadcast_time = current_time
                                        self.last_detected_plate = plate
                                        logger.info(f"📡 Auto-detected: {plate} ({conf:.1%})")
                
            except Exception as e:
                logger.error(f"Detection loop error: {e}")
            
            time.sleep(interval)
    async def initialize(self):
        """Initialize camera with auto-detection"""
        try:
            from config.config_manager import ConfigurationManager
            config = ConfigurationManager()
            
            # Get camera settings from config
            device_path = config.get('hardware.camera.device_path', None)
            camera_index = config.get('hardware.camera.device_index', 0)
            resolution_width = config.get('hardware.camera.resolution_width', 1280)
            resolution_height = config.get('hardware.camera.resolution_height', 720)
            
            # Try to open camera - with auto-detection fallback
            self.cap = None
            
            # Method 1: Try device path first
            if device_path:
                self.cap = cv2.VideoCapture(device_path)
                if self.cap.isOpened():
                    logger.info(f"Camera opened with device path: {device_path}")
            
            # Method 2: Try device index
            if not self.cap or not self.cap.isOpened():
                self.cap = cv2.VideoCapture(camera_index)
                if self.cap.isOpened():
                    logger.info(f"Camera opened with index: {camera_index}")
            
            # Method 3: Auto-detect - scan for available cameras
            if not self.cap or not self.cap.isOpened():
                logger.info("Auto-detecting camera...")
                self.cap = self._auto_detect_camera()
            
            if not self.cap or not self.cap.isOpened():
                logger.error("No camera found after auto-detection")
                return False
            
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, resolution_width)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, resolution_height)
            logger.info(f"Camera initialized at {resolution_width}x{resolution_height}")
            return True
            
        except Exception as e:
            logger.error(f"Camera initialization failed: {e}")
            return False
    
    def _auto_detect_camera(self):
        """Auto-detect available camera by scanning /dev/video* and indices"""
        import os
        
        # List of potential camera devices on Linux
        video_devices = []
        
        # Scan /dev/video* devices - prioritize lower numbers
        if os.path.exists('/dev'):
            devices = [f'/dev/{d}' for d in os.listdir('/dev') if d.startswith('video')]
            # Sort by number (video0, video2, video3, etc)
            video_devices = sorted(devices, key=lambda x: int(x.replace('/dev/video', '') or 0))
        
        # Try each device with MJPEG format
        for device in video_devices:
            try:
                logger.info(f"Trying camera device: {device}")
                cap = cv2.VideoCapture(device, cv2.CAP_V4L2)
                
                if cap.isOpened():
                    # Set MJPEG format for USB webcam (more compatible)
                    cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc('M', 'J', 'P', 'G'))
                    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
                    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
                    cap.set(cv2.CAP_PROP_FPS, 30)
                    
                    # Test if we can actually read from it
                    ret, frame = cap.read()
                    if ret and frame is not None:
                        logger.info(f"✅ Auto-detected working camera: {device}")
                        actual_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                        actual_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                        logger.info(f"   Resolution: {actual_w}x{actual_h}")
                        return cap
                    cap.release()
            except Exception as e:
                logger.debug(f"Device {device} failed: {e}")
                continue
        
        # Fallback: try indices 0-10 with V4L2 backend
        for idx in range(10):
            try:
                logger.info(f"Trying camera index: {idx}")
                cap = cv2.VideoCapture(idx, cv2.CAP_V4L2)
                if cap.isOpened():
                    # Set MJPEG format
                    cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc('M', 'J', 'P', 'G'))
                    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
                    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
                    
                    ret, frame = cap.read()
                    if ret and frame is not None:
                        logger.info(f"✅ Auto-detected working camera at index: {idx}")
                        return cap
                    cap.release()
            except:
                continue
        
        logger.error("❌ No working camera found")
        return None
        
    async def capture_and_recognize(self, attempts: int = 3) -> Optional[Dict[str, Any]]:
        """
        Capture frame and recognize Thai license plate using Pytesseract
        ทำการถ่ายภาพและอ่านป้ายทะเบียนภาษาไทยด้วย Pytesseract
        
        Args:
            attempts: จำนวนครั้งที่พยายามถ่ายภาพ (default: 3)
            
        Returns:
            dict with plate_number, confidence, image_path, timestamp
        """
        ocr = self._get_ocr()  # Lazy load OCR
        if not EASYOCR_AVAILABLE or ocr is None:
            logger.error("EasyOCR not available")
            return None
            
        if not self.cap or not self.cap.isOpened():
            logger.error("Camera not initialized")
            return None
        
        best_result = None
        best_confidence = 0.0
        
        # Try multiple captures for better accuracy
        for attempt in range(attempts):
            ret, frame = self.cap.read()
            
            if not ret:
                logger.warning(f"Failed to capture frame (attempt {attempt + 1})")
                await asyncio.sleep(0.2)
                continue
            
            # Resize for faster OCR processing
            scale = 0.5  # Scale down for speed
            small_frame = cv2.resize(frame, None, fx=scale, fy=scale)
            
            # Try to detect and crop license plate region
            plate_roi = self.detect_plate_region(small_frame)
            ocr_image = plate_roi if plate_roi is not None else small_frame
            
            # Preprocess image for better OCR
            preprocessed = self.preprocess_image(ocr_image)
            
            try:
                # Run EasyOCR - use detail=0 for faster processing
                result = ocr.readtext(preprocessed, detail=1, paragraph=False)
                
                if not result:
                    continue
                
                # Extract license plate from OCR results
                plate_data = self.extract_plate_from_easyocr(result)
                plate_number = plate_data.get('plate', '')
                confidence = plate_data.get('confidence', 0.0)
                
                # Keep best result
                if confidence > best_confidence:
                    best_confidence = confidence
                    best_result = {
                        'plate_number': plate_number,
                        'confidence': confidence,
                        'attempt': attempt + 1,
                        'raw_text': plate_data.get('raw_text', ''),
                        'pattern_matched': plate_data.get('pattern', '')
                    }
                    
                    # Save image with detected plate annotation
                    image_path = self.save_capture(frame, plate_number, confidence)
                    best_result['image_path'] = image_path
                    
                    # Real-time callback to send to UI via WebSocket
                    if self.on_plate_detected and plate_number:
                        current_time = time.time()
                        # Rate limiting - don't spam same plate
                        if (plate_number != self.last_broadcast_plate or 
                            current_time - self.last_broadcast_time > self.broadcast_cooldown):
                            try:
                                self.on_plate_detected({
                                    'type': 'plate_detected',
                                    'plate_number': plate_number,
                                    'confidence': confidence
                                })
                                self.last_broadcast_plate = plate_number
                                self.last_broadcast_time = current_time
                                logger.info(f"📡 Broadcasted plate: {plate_number}")
                            except Exception as e:
                                logger.error(f"Callback error: {e}")
                # If we got high confidence, stop trying
                if confidence >= 0.8:
                    break
                    
            except Exception as e:
                logger.error(f"OCR error (attempt {attempt + 1}): {e}")
                continue
            
            await asyncio.sleep(0.1)  # Brief pause between attempts
        
        if best_result:
            best_result['timestamp'] = datetime.now().isoformat()
            self.last_detected_plate = best_result['plate_number']
            logger.info(f"Detected plate: {best_result['plate_number']} (confidence: {best_confidence:.2f})")
            return best_result
        
        logger.warning("Failed to detect license plate after all attempts")
        return None
    
    def detect_plate_region(self, image: np.ndarray) -> Optional[np.ndarray]:
        """
        Detect license plate region using contour detection
        ตรวจจับพื้นที่ป้ายทะเบียนด้วยการหาขอบเขต
        """
        try:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            
            # Apply adaptive threshold
            binary = cv2.adaptiveThreshold(
                gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                cv2.THRESH_BINARY_INV, 11, 2
            )
            
            # Find contours
            contours, _ = cv2.findContours(
                binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
            )
            
            # Filter contours by aspect ratio (license plates are rectangular)
            plate_candidates = []
            for contour in contours:
                x, y, w, h = cv2.boundingRect(contour)
                aspect_ratio = w / float(h) if h > 0 else 0
                area = w * h
                
                # License plate typically has aspect ratio between 2-5
                if 2.0 <= aspect_ratio <= 5.0 and area > 1000:
                    plate_candidates.append((x, y, w, h, area))
            
            if plate_candidates:
                # Select largest candidate
                plate_candidates.sort(key=lambda x: x[4], reverse=True)
                x, y, w, h, _ = plate_candidates[0]
                
                # Add padding
                padding = 10
                x = max(0, x - padding)
                y = max(0, y - padding)
                w = min(image.shape[1] - x, w + 2 * padding)
                h = min(image.shape[0] - y, h + 2 * padding)
                
                return image[y:y+h, x:x+w]
                
        except Exception as e:
            logger.warning(f"Plate region detection failed: {e}")
        
        return None
    
    def preprocess_image(self, image: np.ndarray) -> np.ndarray:
        """
        Enhance image for better Thai OCR accuracy
        ปรับปรุงภาพเพื่อความแม่นยำในการอ่านตัวอักษรไทย
        """
        # Convert to grayscale if needed
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image.copy()
        
        # Resize if too small or too large
        height, width = gray.shape
        if width < 200:
            scale = 200 / width
            gray = cv2.resize(gray, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
        elif width > 2000:
            scale = 2000 / width
            gray = cv2.resize(gray, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
        
        # Apply CLAHE (Contrast Limited Adaptive Histogram Equalization)
        # Helps with varying lighting conditions
        clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
        enhanced = clahe.apply(gray)
        
        # Denoise
        denoised = cv2.fastNlMeansDenoising(enhanced, None, 10, 7, 21)
        
        # Sharpen image for better character recognition
        kernel = np.array([[-1, -1, -1],
                          [-1,  9, -1],
                          [-1, -1, -1]])
        sharpened = cv2.filter2D(denoised, -1, kernel)
        
        # Final contrast adjustment
        alpha = 1.2  # Contrast control
        beta = 10    # Brightness control
        final = cv2.convertScaleAbs(sharpened, alpha=alpha, beta=beta)
        
        return final
    
    def extract_plate_from_text(self, ocr_text: str) -> Dict[str, Any]:
        """
        Extract Thai license plate number from Pytesseract OCR text
        แยกตัวเลขและตัวอักษรป้ายทะเบียนไทยจากข้อความ OCR
        """
        if not ocr_text:
            return {'plate': '', 'confidence': 0.0, 'raw_text': '', 'pattern': ''}
        
        # Clean text - remove spaces, newlines and normalize
        cleaned_text = ocr_text.replace(" ", "").replace("\n", "").strip()
        
        # Try to match against Thai license plate patterns
        best_match = None
        best_confidence = 0.0
        matched_pattern = ""
        
        for pattern in self.thai_plate_patterns:
            matches = re.finditer(pattern, cleaned_text, re.IGNORECASE)
            for match in matches:
                matched_text = match.group(0)
                # Assign confidence based on pattern match quality
                confidence = 0.8 if len(matched_text) >= 6 else 0.6
                
                if confidence > best_confidence:
                    best_confidence = confidence
                    best_match = matched_text
                    matched_pattern = pattern
        
        # Format plate number
        if best_match:
            formatted_plate = self.format_plate_number(best_match)
            return {
                'plate': formatted_plate,
                'confidence': best_confidence,
                'raw_text': cleaned_text,
                'pattern': matched_pattern
            }
        
        # If no pattern matched, return cleaned text
        return {
            'plate': cleaned_text[:15],  # Limit length
            'confidence': 0.3,
            'raw_text': cleaned_text,
            'pattern': ''
        }
    
    def extract_plate_from_easyocr(self, ocr_result: List) -> Dict[str, Any]:
        """
        Extract Thai license plate number from EasyOCR results
        แยกตัวเลขและตัวอักษรป้ายทะเบียนไทยจากผลลัพธ์ EasyOCR
        """
        if not ocr_result:
            return {'plate': '', 'confidence': 0.0, 'raw_text': '', 'pattern': ''}
        
        # EasyOCR returns: [(bbox, text, confidence), ...]
        all_text = ""
        best_plate = ""
        best_confidence = 0.0
        matched_pattern = ""
        
        for item in ocr_result:
            if len(item) >= 3:
                text = item[1]
                conf = item[2]
                all_text += text + " "
                
                # Try to match plate patterns
                for pattern in self.thai_plate_patterns:
                    match = re.search(pattern, text)
                    if match and conf > best_confidence:
                        best_plate = match.group(0)
                        best_confidence = conf
                        matched_pattern = pattern
        
        # If no pattern matched, try combined text
        if not best_plate:
            combined = all_text.replace(" ", "")
            for pattern in self.thai_plate_patterns:
                match = re.search(pattern, combined)
                if match:
                    best_plate = match.group(0)
                    best_confidence = 0.6
                    matched_pattern = pattern
                    break
        
        # Format plate number
        if best_plate:
            formatted_plate = self.format_plate_number(best_plate)
            return {
                'plate': formatted_plate,
                'confidence': best_confidence,
                'raw_text': all_text.strip(),
                'pattern': matched_pattern
            }
        
        return {
            'plate': '',
            'confidence': 0.0,
            'raw_text': all_text.strip(),
            'pattern': ''
        }
    
    def extract_plate_number(self, ocr_result: List) -> Dict[str, Any]:
        """
        Extract Thai license plate number from OCR results (legacy for PaddleOCR)
        แยกตัวเลขและตัวอักษรป้ายทะเบียนไทยจากผลลัพธ์ OCR
        """
        if not ocr_result or not ocr_result[0]:
            return {'plate': '', 'confidence': 0.0, 'raw_text': '', 'pattern': ''}
        
        # Collect all detected text with confidence scores
        detected_items = []
        all_text = ""
        
        for line in ocr_result:
            if not line:
                continue
            for word_info in line:
                if len(word_info) >= 2:
                    text = word_info[1][0]  # Detected text
                    confidence = word_info[1][1]  # Confidence score
                    detected_items.append((text, confidence))
                    all_text += text + " "
        
        # Clean text - remove spaces and normalize
        cleaned_text = all_text.replace(" ", "").strip()
        
        # Try to match against Thai license plate patterns
        best_match = None
        best_confidence = 0.0
        matched_pattern = ""
        
        for pattern in self.thai_plate_patterns:
            matches = re.finditer(pattern, cleaned_text, re.IGNORECASE)
            for match in matches:
                matched_text = match.group(0)
                
                # Calculate average confidence for matched text
                # Find corresponding confidence scores
                text_confidence = 0.0
                matched_length = 0
                for item_text, item_conf in detected_items:
                    if item_text in matched_text or matched_text in item_text:
                        text_confidence += item_conf
                        matched_length += len(item_text)
                
                if matched_length > 0:
                    avg_confidence = text_confidence / len(detected_items) if detected_items else 0.5
                else:
                    avg_confidence = 0.5
                
                if avg_confidence > best_confidence:
                    best_confidence = avg_confidence
                    best_match = matched_text
                    matched_pattern = pattern
        
        # Format plate number (ensure proper format)
        if best_match:
            # Normalize dash position
            formatted_plate = self.format_plate_number(best_match)
            return {
                'plate': formatted_plate,
                'confidence': best_confidence,
                'raw_text': cleaned_text,
                'pattern': matched_pattern
            }
        
        # If no pattern matched, try to return cleaned text
        # This might still be useful for manual verification
        return {
            'plate': cleaned_text[:15],  # Limit length
            'confidence': 0.3,  # Low confidence for unmatched text
            'raw_text': cleaned_text,
            'pattern': ''
        }
    
    def format_plate_number(self, plate: str) -> str:
        """
        Format license plate number to standard format
        จัดรูปแบบป้ายทะเบียนให้เป็นมาตรฐาน: ตัวเลข-ตัวอักษรไทย-ขีด-ตัวเลข
        """
        # Remove all spaces
        plate = plate.replace(" ", "")
        
        # Normalize dash position
        # Pattern: ตัวเลข + ตัวอักษรไทย + ขีด + ตัวเลข
        # Example: 1กข-1234, กข-1234
        
        # If no dash, try to insert one
        if '-' not in plate:
            # Try to find pattern: numbers + Thai chars + numbers
            # Insert dash before last 4 digits if they're numbers
            match = re.match(r'(.+?)(\d{4})$', plate)
            if match:
                plate = match.group(1) + '-' + match.group(2)
        else:
            # Ensure single dash
            parts = plate.split('-')
            if len(parts) == 2:
                plate = parts[0] + '-' + parts[1]
            else:
                # Multiple dashes, keep first one
                plate = '-'.join(parts[:2])
        
        # Convert to uppercase for English characters
        plate = plate.upper()
        
        return plate
    
    def save_capture(self, image: np.ndarray, plate_number: str, confidence: float = 0.0) -> str:
        """
        Save captured image with plate number annotation
        บันทึกภาพที่ถ่ายพร้อมข้อมูลป้ายทะเบียน
        """
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            
            # Create filename
            safe_plate = plate_number.replace('-', '_').replace(' ', '_')
            filename = f"plate_{timestamp}_{safe_plate}_conf{confidence:.2f}.jpg"
            filepath = self.image_save_dir / filename
            
            # Annotate image with plate number
            annotated = image.copy()
            cv2.putText(
                annotated,
                f"Plate: {plate_number} ({confidence:.2f})",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )
            cv2.putText(
                annotated,
                datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2
            )
            
            # Save image
            cv2.imwrite(str(filepath), annotated)
            logger.info(f"Saved capture: {filepath}")
            
            return str(filepath)
            
        except Exception as e:
            logger.error(f"Failed to save capture: {e}")
            return ""