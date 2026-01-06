#!/bin/bash
# Wrapper script to run GUI on macOS with compatibility settings
# This bypasses macOS version check issues

# Set environment variables before Python starts
export PYTHON_SKIP_VERSION_CHECK=1
export MACOSX_DEPLOYMENT_TARGET=10.13

# Try to prevent version check errors
export OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES

# Run the GUI
cd "$(dirname "$0")"
python3 gui/employee_gui.py "$@"

