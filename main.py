# main.py
import asyncio
import logging
from datetime import datetime
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import uvicorn

# Import all modules
from config.config_manager import ConfigurationManager
from auth.user_manager import UserManager
from core.weighing_state_machine import WeighingStateMachine
from hardware.serial_handler import WeightIndicatorReader
# Camera/OCR disabled - uncomment if needed:
# from hardware.camera_ocr import LicensePlateRecognizer
from hardware.gpio_controller import ESP32RelayController
from hardware.printer_service import TicketPrinter
from monitoring.health_checker import SystemHealthMonitor
from monitoring.audit_logger import AuditLogger
from monitoring.metrics_exporter import MetricsExporter
from core.recovery_manager import AutoRecoveryManager
from core.backup_manager import BackupManager
from reports.report_generator import ReportGenerator
from reports.dashboard_analytics import DashboardAnalytics

# Initialize FastAPI app
app = FastAPI(title="Sugarcane Weighbridge System", version="1.0.0")

# Global state
config = None
hardware_controllers = {}
state_machine = None
health_monitor = None
recovery_manager = None
backup_manager = None

@app.on_event("startup")
async def startup_event():
    """Initialize all system components on startup"""
    global config, hardware_controllers, state_machine, health_monitor
    global recovery_manager, backup_manager
    
    # Setup logging
    audit_logger = AuditLogger()
    audit_logger.log_system_event('startup', {'timestamp': datetime.now().isoformat()})
    
    logging.info("Starting Sugarcane Weighbridge System...")
    
    # Load configuration
    config = ConfigurationManager()
    validation_errors = config.validate_configuration()
    
    if validation_errors:
        logging.error(f"Configuration errors: {validation_errors}")
        raise Exception("Configuration validation failed")
    
    # Initialize database
    import sqlite3
    from pathlib import Path
    
    db_path = config.get('database.local_db_path', 'data/local.db')
    # Create database directory if it doesn't exist
    db_dir = Path(db_path).parent
    db_dir.mkdir(parents=True, exist_ok=True)
    
    # Initialize database connection
    db = sqlite3.connect(db_path)
    
    # ==========================================
    # WEIGHT READING DISABLED IN MAIN.PY
    # ==========================================
    # Weight reading is now handled by weight_server.py (port 8001)
    # to avoid serial port conflict
    # Run: python3 weight_server.py
    # ==========================================
    
    # try:
    #     hardware_controllers['weight'] = WeightIndicatorReader(
    #         port=config.get('hardware.serial_port.port'),
    #         baudrate=config.get('hardware.serial_port.baudrate')
    #     )
    #     await hardware_controllers['weight'].connect()
    #     logging.info("✓ Weight indicator connected")
    #     
    #     # Register callback to broadcast weight updates via WebSocket
    #     from core.websocket_manager import connection_manager
    #     
    #     async def weight_update_callback(weight_data):
    #         """Callback to send weight updates to all WebSocket clients"""
    #         await connection_manager.send_weight_update(
    #             weight=weight_data['weight'],
    #             stable=weight_data['stable']
    #         )
    #         # Also send connected status with weight update
    #         await connection_manager.send_scale_status(
    #             connected=True,
    #             port=hardware_controllers['weight'].port
    #         )
    #     
    #     hardware_controllers['weight'].callbacks.append(weight_update_callback)
    #     
    #     # Start continuous weight reading in background
    #     asyncio.create_task(hardware_controllers['weight'].read_weight_continuous())
    #     logging.info("✓ Weight continuous reading started")
    #     
    #     # Send initial connected status
    #     asyncio.create_task(connection_manager.send_scale_status(
    #         connected=True,
    #         port=config.get('hardware.serial_port.port')
    #     ))
    #     
    # except Exception as e:
    #     logging.error(f"Failed to connect weight indicator: {e}")
    #     # Send disconnected status
    #     from core.websocket_manager import connection_manager
    #     asyncio.create_task(connection_manager.send_scale_status(
    #         connected=False,
    #         error=str(e)
    #     ))
    
    logging.info("ℹ️ Weight reading handled by weight_server.py (port 8001)")
    
    # Camera/OCR DISABLED for faster startup
    # Uncomment to enable:
    # try:
    #     hardware_controllers['camera'] = LicensePlateRecognizer(
    #         camera_index=config.get('hardware.camera.device_index')
    #     )
    #     await hardware_controllers['camera'].initialize()
    #     logging.info("✓ Camera initialized")
    # except Exception as e:
    #     logging.error(f"Failed to initialize camera: {e}")
    logging.info("ℹ Camera/OCR feature is DISABLED")
    
    try:
        hardware_controllers['gpio'] = ESP32RelayController(
            esp32_ip=config.get('hardware.esp32.ip_address')
        )
        logging.info("✓ ESP32 controller initialized")
        
    except Exception as e:
        logging.error(f"Failed to initialize ESP32: {e}")
    
    try:
        hardware_controllers['printer'] = TicketPrinter()
        logging.info("✓ Printer initialized")
        
    except Exception as e:
        logging.error(f"Failed to initialize printer: {e}")
    
    # Initialize monitoring
    health_monitor = SystemHealthMonitor()
    asyncio.create_task(health_monitor.continuous_monitoring())
    logging.info("✓ Health monitoring started")
    
    # Initialize recovery manager
    recovery_manager = AutoRecoveryManager(hardware_controllers)
    
    # Register recovery callbacks
    async def recovery_callback(alert_data):
        component = alert_data['component']
        if alert_data['severity'] == 'critical':
            await recovery_manager.attempt_recovery(component)
    
    health_monitor.alert_callbacks.append(recovery_callback)
    
    # Initialize backup manager
    backup_manager = BackupManager()
    asyncio.create_task(backup_manager.automated_backup_schedule())
    logging.info("✓ Backup manager started")
    
    # Initialize state machine
    state_machine = WeighingStateMachine(hardware_controllers)
    asyncio.create_task(state_machine.run())
    logging.info("✓ State machine started")
    
    # Start metrics exporter (disabled - not needed for production)
    # try:
    #     metrics = MetricsExporter()
    #     metrics.start_metrics_server(port=config.get('monitoring.metrics_port'))
    #     logging.info("✓ Metrics exporter started")
    # except Exception as e:
    #     logging.warning(f"Metrics server disabled: {e}")
    logging.info("ℹ Metrics exporter is DISABLED")
    
    logging.info("=" * 60)
    logging.info("System initialization complete!")
    logging.info("System is ready for operation")
    logging.info("=" * 60)

@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    logging.info("Shutting down system...")
    
    # Close hardware connections
    if 'weight' in hardware_controllers and hardware_controllers['weight'].serial_conn:
        hardware_controllers['weight'].serial_conn.close()
    
    if 'camera' in hardware_controllers and hardware_controllers['camera'].cap:
        hardware_controllers['camera'].cap.release()
    
    # Create shutdown backup
    if backup_manager:
        await backup_manager.create_full_backup()
    
    audit_logger = AuditLogger()
    audit_logger.log_system_event('shutdown', {'timestamp': datetime.now().isoformat()})
    
    logging.info("System shutdown complete")

# WebSocket for real-time updates
from core.websocket_manager import connection_manager

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket connection for real-time updates"""
    await connection_manager.connect(websocket)
    
    try:
        # Start heartbeat task if not already running
        if not hasattr(connection_manager, '_heartbeat_task') or connection_manager._heartbeat_task.done():
            connection_manager._heartbeat_task = asyncio.create_task(connection_manager.heartbeat_task())
        
        while True:
            # Wait for messages from client
            try:
                message = await websocket.receive_json()
                await connection_manager.handle_client_message(websocket, message)
            except Exception as e:
                logging.error(f"Error handling client message: {e}")
                break
                
    except WebSocketDisconnect:
        logging.info("WebSocket client disconnected")
    except Exception as e:
        logging.error(f"WebSocket error: {e}")
    finally:
        await connection_manager.disconnect(websocket)

# Serve frontend
# Create static directory if it doesn't exist
import os
static_dir = "frontend/static"
if not os.path.exists(static_dir):
    os.makedirs(static_dir, exist_ok=True)
    
try:
    app.mount("/static", StaticFiles(directory=static_dir), name="static")
except Exception as e:
    logging.warning(f"Could not mount static directory: {e}")

# Mount receipts directory for receipt images
receipts_dir = "data/receipts"
if not os.path.exists(receipts_dir):
    os.makedirs(receipts_dir, exist_ok=True)

try:
    app.mount("/data/receipts", StaticFiles(directory=receipts_dir), name="receipts")
    logging.info(f"✓ Receipt images served from /data/receipts")
except Exception as e:
    logging.warning(f"Could not mount receipts directory: {e}")

@app.get("/")
async def read_root():
    """Serve main application page"""
    return FileResponse("frontend/index.html")

@app.get("/login")
async def read_login():
    """Serve login page"""
    return FileResponse("frontend/login.html")

@app.get("/dashboard")
async def read_dashboard(request: Request):
    """Serve owner dashboard page - requires authentication"""
    from api.auth_endpoints import get_session_token, verify_session
    
    token = get_session_token(request)
    if not verify_session(token):
        # Redirect to login page
        from fastapi.responses import RedirectResponse
        return RedirectResponse(url="/login?next=/dashboard", status_code=302)
    
    return FileResponse("frontend/dashboard.html")

# API endpoints
from api.weighing_endpoints import router as weighing_router
from api.farmer_endpoints import router as farmer_router
from api.report_endpoints import router as report_router
from api.settings_endpoints import router as settings_router
# from api.camera_stream import router as camera_router  # DISABLED - no camera/OCR
from api.dashboard_endpoints import router as dashboard_router
from api.auth_endpoints import router as auth_router

app.include_router(weighing_router, prefix="/api")
app.include_router(farmer_router, prefix="/api")
app.include_router(report_router, prefix="/api")
app.include_router(settings_router, prefix="/api")
# app.include_router(camera_router, prefix="/api")  # DISABLED
app.include_router(dashboard_router, prefix="/api")
app.include_router(auth_router, prefix="/api")

if __name__ == "__main__":
    # Run the application
    config_manager = ConfigurationManager()
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=False,  # Disable in production
        workers=1,  # Single worker for hardware access
        log_level="info"
    )