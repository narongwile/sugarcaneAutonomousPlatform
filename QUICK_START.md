# Quick Start Guide

## Prerequisites

1. **Python 3.8+** installed
2. **SQLite** database (included with Python)
3. Hardware interfaces configured (optional for testing)

## Installation

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Create configuration:**
   - Configuration file will be auto-generated at `config/settings.yaml`
   - Edit as needed for your hardware setup

3. **Initialize database:**
```bash
sqlite3 data/local.db < schema.sql
```

## Running the System

### Option 1: Backend Server Only
```bash
python main.py
```

The server will start at `http://localhost:8000`

### Option 2: Using Uvicorn
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### Option 3: Using Docker
```bash
docker-compose up -d
```

## Accessing the Interfaces

### 1. Owner Dashboard (Web Browser)
- Open browser and navigate to: `http://localhost:8000`
- Real-time monitoring dashboard
- WebSocket connection for live updates

### 2. Employee GUI (Python Application)
```bash
python gui/employee_gui.py
```

- Desktop application for site employees
- Real-time weight display
- Manual plate entry
- Farmer information lookup

## API Documentation

Once the server is running, access the API documentation:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## API Endpoints

### Weighing Records
- `GET /api/weighing` - List weighing records
- `GET /api/weighing/{id}` - Get specific record
- `POST /api/weighing` - Create new record
- `PUT /api/weighing/{id}` - Update record
- `DELETE /api/weighing/{id}` - Delete record

### Farmers
- `GET /api/farmers` - List all farmers
- `GET /api/farmers/{id}` - Get specific farmer
- `GET /api/farmers/by-plate/{plate}` - Get farmer by license plate
- `POST /api/farmers` - Create new farmer
- `PUT /api/farmers/{id}` - Update farmer

### Reports
- `GET /api/reports/daily?report_date=YYYY-MM-DD` - Daily report
- `GET /api/reports/monthly?year=YYYY&month=MM` - Monthly report
- `GET /api/reports/farmer/{id}?start_date=...&end_date=...` - Farmer report
- `GET /api/reports/export/csv?report_type=...` - Export CSV

## WebSocket Connection

Connect to WebSocket for real-time updates:
```javascript
const ws = new WebSocket('ws://localhost:8000/ws');
```

### Message Types

**From Server:**
- `weight_update` - Weight changes
- `plate_detected` - License plate detected
- `farmer_info` - Farmer information
- `state_change` - System state changes
- `system_status` - System status updates
- `error` - Error messages

**To Server:**
- `confirm_weighing` - Confirm weighing action
- `manual_plate_entry` - Manual plate entry
- `ping` - Heartbeat

## Troubleshooting

### Connection Issues

1. **WebSocket not connecting:**
   - Check if server is running
   - Verify port 8000 is not blocked
   - Check firewall settings

2. **API not responding:**
   - Check server logs
   - Verify database is initialized
   - Check configuration file

3. **GUI not starting:**
   - Ensure tkinter is installed (usually included)
   - Check Python version (3.8+)
   - Verify all dependencies installed

### Hardware Issues

1. **Weight indicator not working:**
   - Check serial port configuration
   - Verify hardware connection
   - Check permissions for serial port

2. **Camera not working:**
   - Check camera device index
   - Verify camera permissions
   - Check USB connection

3. **ESP32 not responding:**
   - Verify IP address configuration
   - Check network connectivity
   - Test ESP32 directly

## Configuration

Edit `config/settings.yaml` for:

- **Hardware Settings:**
  - Serial port configuration
  - Camera settings
  - ESP32 IP address
  - Printer settings

- **Weighing Settings:**
  - Weight thresholds
  - Stability parameters
  - Barrier timing

- **Database Settings:**
  - Database path
  - Backup configuration

- **Sync Settings:**
  - Cloud API URL
  - Sync intervals

## Development

### Project Structure

```
sugarcaneAutonomousPlatform/
├── api/              # API endpoints
├── auth/             # Authentication
├── config/           # Configuration
├── core/             # Core logic
├── frontend/         # Web dashboard
├── gui/              # Employee GUI
├── hardware/         # Hardware interfaces
├── integrations/     # External integrations
├── monitoring/       # Monitoring & logging
├── reports/          # Report generation
└── main.py          # Main application
```

### Running Tests

```bash
# Run hardware tests
python test_hardware.py

# Run API tests (to be implemented)
pytest tests/
```

## Production Deployment

See `docker-compose.production.yml` for production configuration.

For Kubernetes deployment, see:
- `k8s/deployment.yaml`
- `argocd/application.yaml`

## Support

For detailed documentation, see:
- `readme.md` - User guide
- `ANALYSIS_AND_IMPROVEMENTS.md` - Technical analysis
- `IMPLEMENTATION_SUMMARY.md` - Implementation details

