# api/camera_stream.py
"""
Camera Streaming Endpoint for Sugarcane Weighbridge System
MJPEG streaming from backend webcam to frontend
Background thread-based streaming to avoid blocking server
"""

import cv2
import asyncio
import logging
import threading
import time
from fastapi import APIRouter, Response
from fastapi.responses import StreamingResponse
from typing import Generator, Optional
from collections import deque

router = APIRouter()
logger = logging.getLogger(__name__)


class BackgroundCameraCapture:
    """
    Background camera capture running in separate thread
    ทำงาน parallel ไม่บล็อค server หลัก
    """
    
    def __init__(self, buffer_size: int = 3):
        self.camera = None
        self.frame_buffer = deque(maxlen=buffer_size)
        self.running = False
        self.thread: Optional[threading.Thread] = None
        self.lock = threading.Lock()
        self.last_frame_time = 0
        self.fps = 0
        
    def start(self) -> bool:
        """Start background capture thread"""
        if self.running:
            return True
        
        # Initialize camera
        self.camera = self._init_camera()
        if self.camera is None:
            return False
        
        self.running = True
        self.thread = threading.Thread(target=self._capture_loop, daemon=True)
        self.thread.start()
        logger.info("✅ Background camera capture started")
        return True
    
    def stop(self):
        """Stop background capture"""
        self.running = False
        if self.thread:
            self.thread.join(timeout=2)
        if self.camera:
            self.camera.release()
            self.camera = None
        logger.info("Camera capture stopped")
    
    def _init_camera(self):
        """Initialize camera with auto-detection"""
        from config.config_manager import ConfigurationManager
        config = ConfigurationManager()
        
        device_path = config.get('hardware.camera.device_path', '/dev/video0')
        device_index = config.get('hardware.camera.device_index', 0)
        
        backends = [
            (cv2.CAP_ANY, "ANY"),
            (cv2.CAP_V4L2, "V4L2"),
            (cv2.CAP_GSTREAMER, "GStreamer"),
        ]
        
        # Try device path first
        for backend, name in backends:
            try:
                cam = cv2.VideoCapture(device_path, backend)
                if cam.isOpened():
                    ret, frame = cam.read()
                    if ret and frame is not None:
                        self._configure_camera(cam)
                        logger.info(f"✅ Camera opened: {device_path} with {name}")
                        return cam
                    cam.release()
            except Exception as e:
                logger.debug(f"Backend {name} failed: {e}")
        
        # Try device index
        for backend, name in backends:
            try:
                cam = cv2.VideoCapture(device_index, backend)
                if cam.isOpened():
                    ret, frame = cam.read()
                    if ret and frame is not None:
                        self._configure_camera(cam)
                        logger.info(f"✅ Camera opened: index {device_index} with {name}")
                        return cam
                    cam.release()
            except Exception as e:
                logger.debug(f"Backend {name} failed: {e}")
        
        # Auto-detect from /dev/video*
        import os
        if os.path.exists('/dev'):
            video_devices = sorted([f'/dev/{d}' for d in os.listdir('/dev') if d.startswith('video')])
            for path in video_devices:
                try:
                    cam = cv2.VideoCapture(path)
                    if cam.isOpened():
                        ret, frame = cam.read()
                        if ret and frame is not None:
                            self._configure_camera(cam)
                            logger.info(f"✅ Camera auto-detected: {path}")
                            return cam
                        cam.release()
                except:
                    continue
        
        logger.error("❌ Failed to open camera")
        return None
    
    def _configure_camera(self, cam):
        """Configure camera settings"""
        cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc('M', 'J', 'P', 'G'))
        cam.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        cam.set(cv2.CAP_PROP_FPS, 30)
        cam.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Reduce buffer for low latency
    
    def _capture_loop(self):
        """Background capture loop - runs in separate thread"""
        frame_count = 0
        fps_start_time = time.time()
        
        while self.running and self.camera and self.camera.isOpened():
            try:
                ret, frame = self.camera.read()
                
                if ret and frame is not None:
                    # Encode to JPEG
                    ret, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
                    
                    if ret:
                        with self.lock:
                            self.frame_buffer.append(buffer.tobytes())
                            self.last_frame_time = time.time()
                        
                        frame_count += 1
                        
                        # Calculate FPS every second
                        elapsed = time.time() - fps_start_time
                        if elapsed >= 1.0:
                            self.fps = frame_count / elapsed
                            frame_count = 0
                            fps_start_time = time.time()
                
                # Small sleep to prevent CPU overload (~30fps max)
                time.sleep(0.033)
                
            except Exception as e:
                logger.error(f"Capture error: {e}")
                time.sleep(0.1)
        
        logger.info("Capture loop ended")
    
    def get_frame(self) -> Optional[bytes]:
        """Get latest frame from buffer (non-blocking)"""
        with self.lock:
            if self.frame_buffer:
                return self.frame_buffer[-1]  # Return newest frame
        return None
    
    def is_running(self) -> bool:
        return self.running and self.camera is not None
    
    def get_status(self) -> dict:
        """Get camera status"""
        return {
            "available": self.is_running(),
            "fps": round(self.fps, 1),
            "buffer_size": len(self.frame_buffer),
            "last_frame_age": time.time() - self.last_frame_time if self.last_frame_time else 0
        }


# Global background camera instance
background_camera = BackgroundCameraCapture()


def ensure_camera_running():
    """Ensure background camera is running"""
    if not background_camera.is_running():
        background_camera.start()


def generate_frames() -> Generator[bytes, None, None]:
    """Generate MJPEG frames from background buffer (non-blocking)"""
    ensure_camera_running()
    
    while True:
        frame = background_camera.get_frame()
        
        if frame:
            yield b'--frame\r\n'
            yield b'Content-Type: image/jpeg\r\n\r\n'
            yield frame
            yield b'\r\n'
        
        # Yield control to other tasks
        time.sleep(0.033)  # ~30fps


@router.get("/camera/stream")
async def camera_stream():
    """
    MJPEG stream endpoint for camera feed
    ใช้สำหรับแสดงภาพกล้องแบบ real-time บน frontend
    Background streaming - ไม่บล็อค server
    """
    ensure_camera_running()
    
    return StreamingResponse(
        generate_frames(),
        media_type='multipart/x-mixed-replace; boundary=frame'
    )


@router.get("/camera/snapshot")
async def camera_snapshot():
    """
    Get single frame from background buffer
    ถ่ายภาพเดี่ยวจาก buffer (เร็วมาก)
    """
    ensure_camera_running()
    
    frame = background_camera.get_frame()
    
    if frame is None:
        return Response(content="Camera not available", status_code=503)
    
    return Response(
        content=frame,
        media_type='image/jpeg'
    )


@router.get("/camera/status")
async def camera_status():
    """
    Get camera status
    ตรวจสอบสถานะกล้อง
    """
    return background_camera.get_status()


@router.post("/camera/start")
async def camera_start():
    """Start background camera capture"""
    success = background_camera.start()
    return {
        "success": success,
        "message": "Camera started" if success else "Failed to start camera"
    }


@router.post("/camera/stop")
async def camera_stop():
    """Stop background camera capture"""
    background_camera.stop()
    return {"success": True, "message": "Camera stopped"}


# ===== OCR Feature DISABLED =====
# EasyOCR has been removed to improve server startup time
# OCR endpoints return 'disabled' status

def get_easyocr():
    """OCR disabled - always returns None"""
    return None

def is_easyocr_ready():
    """OCR disabled - always returns False"""
    return False

def get_easyocr_status():
    """OCR disabled status"""
    return {"status": "disabled", "message": "OCR ปิดใช้งาน"}


@router.get("/camera/ocr")
async def camera_ocr_scan():
    """OCR scan - DISABLED"""
    return {
        "success": False,
        "error": "ฟีเจอร์ OCR ถูกปิดใช้งาน - กรุณาพิมพ์ทะเบียนเอง"
    }


@router.post("/camera/ocr")
async def camera_ocr_scan_post():
    """OCR scan POST - DISABLED"""
    return await camera_ocr_scan()


@router.get("/camera/ocr/status")
async def camera_ocr_status():
    """OCR status - DISABLED"""
    return {
        "ocr_ready": False,
        "status": "disabled",
        "message": "OCR ปิดใช้งาน"
    }
