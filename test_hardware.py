# test_hardware.py
import asyncio
import sys

async def test_serial_port():
    """Test serial port connection"""
    print("\n[1/4] Testing Serial Port Connection...")
    try:
        import serial
        port = input("Enter serial port (e.g., COM1 or /dev/ttyUSB0): ")
        baudrate = int(input("Enter baudrate (default 9600): ") or "9600")
        
        ser = serial.Serial(port, baudrate, timeout=2)
        print(f"✓ Connected to {port} at {baudrate} baud")
        
        print("Reading data for 5 seconds...")
        import time
        end_time = time.time() + 5
        
        while time.time() < end_time:
            if ser.in_waiting > 0:
                data = ser.readline()
                print(f"  Received: {data}")
        
        ser.close()
        print("✓ Serial port test completed")
        return True
        
    except Exception as e:
        print(f"✗ Serial port test failed: {e}")
        return False

async def test_camera():
    """Test camera connection"""
    print("\n[2/4] Testing Camera Connection...")
    try:
        import cv2
        
        camera_index = int(input("Enter camera index (default 0): ") or "0")
        cap = cv2.VideoCapture(camera_index)
        
        if not cap.isOpened():
            print("✗ Camera not accessible")
            return False
        
        print("✓ Camera opened successfully")
        
        ret, frame = cap.read()
        if ret:
            print(f"✓ Frame captured: {frame.shape}")
            cv2.imwrite('test_camera_capture.jpg', frame)
            print("  Test image saved as: test_camera_capture.jpg")
        else:
            print("✗ Failed to capture frame")
            cap.release()
            return False
        
        cap.release()
        print("✓ Camera test completed")
        return True
        
    except Exception as e:
        print(f"✗ Camera test failed: {e}")
        return False

async def test_esp32():
    """Test ESP32 connection"""
    print("\n[3/4] Testing ESP32 Connection...")
    try:
        import aiohttp
        
        esp32_ip = input("Enter ESP32 IP address (e.g., 192.168.1.100): ")
        
        async with aiohttp.ClientSession() as session:
            # Test connection
            async with session.get(
                f"http://{esp32_ip}/",
                timeout=aiohttp.ClientTimeout(total=5)
            ) as response:
                if response.status == 200:
                    print(f"✓ Connected to ESP32 at {esp32_ip}")
                else:
                    print(f"✗ ESP32 responded with status: {response.status}")
                    return False
            
            # Test relay control
            print("Testing relay control...")
            async with session.post(
                f"http://{esp32_ip}/api/relay",
                json={'device': 'test', 'action': 'on'},
                timeout=aiohttp.ClientTimeout(total=5)
            ) as response:
                if response.status == 200:
                    print("✓ Relay control working")
                else:
                    print("✗ Relay control failed")
                    return False
        
        print("✓ ESP32 test completed")
        return True
        
    except Exception as e:
        print(f"✗ ESP32 test failed: {e}")
        return False

async def test_printer():
    """Test printer connection"""
    print("\n[4/4] Testing Printer Connection...")
    try:
        from escpos.printer import Usb
        
        print("Searching for USB printers...")
        print("Note: You may need to install printer drivers first")
        
        vendor_id = input("Enter vendor ID (hex, e.g., 0x04b8): ")
        product_id = input("Enter product ID (hex, e.g., 0x0e15): ")
        
        printer = Usb(int(vendor_id, 16), int(product_id, 16))
        print("✓ Printer connected")
        
        test_print = input("Print test page? (y/n): ")
        if test_print.lower() == 'y':
            printer.text("=== TEST PRINT ===\n")
            printer.text("Sugarcane Weighbridge\n")
            printer.text("System Test\n")
            printer.text(f"Time: {datetime.now()}\n")
            printer.text("==================\n")
            printer.cut()
            print("✓ Test page printed")
        
        print("✓ Printer test completed")
        return True
        
    except Exception as e:
        print(f"✗ Printer test failed: {e}")
        print("  Common issues:")
        print("  - Printer not connected")
        print("  - Wrong vendor/product ID")
        print("  - Driver not installed")
        print("  - Permission issues (Linux)")
        return False

async def test_database():
    """Test database connection"""
    print("\n[5/5] Testing Database...")
    try:
        import sqlite3
        
        conn = sqlite3.connect('data/local.db')
        cursor = conn.cursor()
        
        # Test write
        cursor.execute("CREATE TABLE IF NOT EXISTS test (id INTEGER, data TEXT)")
        cursor.execute("INSERT INTO test VALUES (1, 'test')")
        conn.commit()
        
        # Test read
        cursor.execute("SELECT * FROM test")
        result = cursor.fetchone()
        
        # Cleanup
        cursor.execute("DROP TABLE test")
        conn.commit()
        conn.close()
        
        print("✓ Database read/write test passed")
        return True
        
    except Exception as e:
        print(f"✗ Database test failed: {e}")
        return False

async def main():
    print("=" * 60)
    print("Hardware Testing Suite")
    print("=" * 60)
    
    results = {
        'serial': await test_serial_port(),
        'camera': await test_camera(),
        'esp32': await test_esp32(),
        'printer': await test_printer(),
        'database': await test_database()
    }
    
    print("\n" + "=" * 60)
    print("Test Results Summary")
    print("=" * 60)
    
    for component, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{component.ljust(15)}: {status}")
    
    all_passed = all(results.values())
    
    print("\n" + "=" * 60)
    if all_passed:
        print("All tests passed! System is ready for operation.")
    else:
        print("Some tests failed. Please fix issues before running the system.")
    print("=" * 60)

if __name__ == '__main__':
    asyncio.run(main())