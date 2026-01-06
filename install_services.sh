#!/bin/bash
# ==================================================
# Installation Script for Weighbridge Services
# Run this on Raspberry Pi as root/sudo
# ==================================================

set -e

echo "=================================================="
echo "  Installing Weighbridge Services"
echo "=================================================="

# Create log directory
echo "📁 Creating log directory..."
sudo mkdir -p /var/log/weighbridge
sudo chown admin:admin /var/log/weighbridge

# Copy service files
echo "📋 Copying service files..."
sudo cp weight_server.service /etc/systemd/system/
sudo cp weighbridge.service /etc/systemd/system/
sudo cp cloudflared.service /etc/systemd/system/

# Reload systemd
echo "🔄 Reloading systemd..."
sudo systemctl daemon-reload

# Enable services (auto-start on boot)
echo "✅ Enabling services..."
sudo systemctl enable weight_server.service
sudo systemctl enable weighbridge.service
sudo systemctl enable cloudflared.service

# Start services
echo "🚀 Starting services..."
sudo systemctl start weight_server.service
sleep 2
sudo systemctl start weighbridge.service
sleep 2
sudo systemctl start cloudflared.service

# Check status
echo ""
echo "=================================================="
echo "  Service Status"
echo "=================================================="
echo ""
echo "Weight Server:"
sudo systemctl status weight_server.service --no-pager -l | head -5
echo ""
echo "Weighbridge:"
sudo systemctl status weighbridge.service --no-pager -l | head -5
echo ""
echo "Cloudflared:"
sudo systemctl status cloudflared.service --no-pager -l | head -5
echo ""
echo "=================================================="
echo "  Installation Complete!"
echo "=================================================="
echo ""
echo "📌 Useful commands:"
echo "   sudo systemctl status weight_server"
echo "   sudo systemctl status weighbridge"
echo "   sudo systemctl status cloudflared"
echo ""
echo "   sudo journalctl -u weighbridge -f"
echo "   sudo journalctl -u weight_server -f"
echo "   sudo journalctl -u cloudflared -f"
echo ""
echo "   sudo systemctl restart weighbridge"
echo "   sudo systemctl restart weight_server"
echo "   sudo systemctl restart cloudflared"
echo ""
