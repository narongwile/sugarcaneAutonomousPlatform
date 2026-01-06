#!/bin/bash
# macOS build script for Sugarcane Weighbridge System
# Creates .app bundles in the 'dist' folder

echo "========================================"
echo "Building macOS Applications"
echo "========================================"
echo

# Check for Python 3
if ! command -v python3 &> /dev/null
then
    echo "Error: python3 is not installed. Please install Python 3."
    exit 1
fi

echo "--> Step 1: Installing build dependencies..."
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements_build_macos.txt
if [ $? -ne 0 ]; then
    echo "Error: Failed to install build dependencies. Aborting."
    exit 1
fi
echo "✓ Dependencies installed."
echo

echo "--> Step 2: Building the main server application..."
if [ -f "setup_server.py" ]; then
    python3 setup_server.py py2app
    if [ $? -ne 0 ]; then
        echo "Error: Failed to build the server application. Aborting."
        exit 1
    fi
    echo "✓ Server application built successfully."
else
    echo "Warning: setup_server.py not found. Skipping server build."
fi
echo

echo "--> Step 3: Building the Employee GUI application..."
if [ -f "setup_gui.py" ]; then
    python3 setup_gui.py py2app
    if [ $? -ne 0 ]; then
        echo "Error: Failed to build the GUI application. Aborting."
        exit 1
    fi
    echo "✓ GUI application built successfully."
else
    echo "Warning: setup_gui.py not found. Skipping GUI build."
fi
echo

echo "========================================"
echo "Build Complete!"
echo "========================================"
echo
echo "Application bundles are located in the 'dist' folder:"
echo "  - dist/SugarcaneWeighbridgeServer.app"
echo "  - dist/EmployeeGUI.app"
echo
echo "To run them, you can double-click the .app file or use:"
echo "  open dist/SugarcaneWeighbridgeServer.app"
echo "  open dist/EmployeeGUI.app"
echo
