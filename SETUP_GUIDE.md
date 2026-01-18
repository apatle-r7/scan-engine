# Vulnerability Scan Engine - Setup & Running Guide

## Quick Start

### 1. Install Dependencies
```bash
cd /Users/apatle/scan-engine
python3 -m pip install Flask packaging
```

### 2. Run the Application
```bash
python3 run.py
```

You'll see output like:
```
============================================================
Vulnerability Scan Engine - Flask Web Console
============================================================

Starting Flask application...
Access the dashboard at: http://127.0.0.1:5000

Press CTRL+C to stop the server
```

### 3. Open the Dashboard
Open your web browser and navigate to:
```
http://127.0.0.1:5000
```

## Project Overview

### Architecture

```
┌─────────────────────────────────────────┐
│      Flask Web Console (Port 5000)      │
│   ┌───────────────────────────────────┐ │
│   │   Dashboard UI (HTML/CSS/JS)      │ │
│   └─────────────────┬─────────────────┘ │
└─────────────────────┼───────────────────┘
                      │
                      ▼
        ┌──────────────────────────┐
        │   Flask API Routes       │
        │ - /api/scan              │
        │ - /api/results           │
        │ - /api/summary           │
        │ - /api/logs              │
        │ - /api/status            │
        └──────────────────────────┘
                      │
                      ▼
        ┌──────────────────────────┐
        │ VulnerabilityScanEngine  │
        │ - Version comparison     │
        │ - VCK file parsing       │
        │ - JSON fingerprint load  │
        │ - Logging                │
        └──────────────────────────┘
                      │
        ┌─────────────┴────────────┐
        ▼                          ▼
    ┌─────────┐          ┌─────────────────┐
    │fingerpr │          │ Content/ (VCK)  │
    │int.json │          │ - PyCharm.vck   │
    │         │          │ - VSCode.vck    │
    └─────────┘          │ - Python.vck    │
                         │ - Docker.vck    │
                         └─────────────────┘
```

## File Structure

```
scan-engine/
├── app/
│   ├── __init__.py              # Flask app routes & API endpoints
│   ├── scan_engine.py           # Core scanning logic
│   ├── templates/
│   │   └── dashboard.html       # Web dashboard UI
│   └── static/
│       ├── style.css            # Dashboard styling
│       └── script.js            # Frontend interactivity
├── data/
│   ├── fingerprint.json         # System inventory (input)
│   └── scan_results.json        # Scan results (output)
├── Content/
│   ├── PyCharm.vck              # PyCharm vulnerabilities
│   ├── VSCode.vck               # VS Code vulnerabilities
│   ├── Python.vck               # Python vulnerabilities
│   └── Docker.vck               # Docker vulnerabilities
├── run.py                       # Application entry point
├── requirements.txt             # Python dependencies
├── README.md                    # Project documentation
├── test_api.py                  # API testing script
└── scan_engine.log              # Activity log (generated)
```

## Key Components

### 1. Scan Engine (scan_engine.py)

**Class: VulnerabilityScanEngine**

**Main Methods:**
- `__init__(base_path)` - Initialize engine with base path
- `load_fingerprint()` - Load installed software from fingerprint.json
- `load_vck_file(vck_file_path)` - Parse XML .vck file
- `compare_versions()` - Compare versions using packaging.version
- `scan_software()` - Scan single software against .vck files
- `run_scan()` - Execute full vulnerability scan
- `get_results()` - Retrieve latest results

**Key Features:**
- ✅ Robust version comparison (PEP 440 compliant)
- ✅ Comprehensive logging (DEBUG, INFO, WARNING levels)
- ✅ XML parsing for .vck files
- ✅ JSON output for results
- ✅ Product name matching (case-insensitive)

### 2. Flask Application (\_\_init\_\_.py)

**Routes:**

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Serve dashboard HTML |
| `/api/scan` | POST | Trigger vulnerability scan |
| `/api/results` | GET | Retrieve latest scan results |
| `/api/summary` | GET | Get scan summary statistics |
| `/api/logs` | GET | Retrieve activity logs |
| `/api/status` | GET | Check app status |

### 3. Web Dashboard

**Features:**
- 🎨 Modern, responsive UI
- 📊 Summary statistics cards
- 📋 Dynamic results table
- 🔍 Real-time scan control
- 📝 Activity log viewer
- ✨ Smooth animations and transitions

**Buttons:**
- **"Scan Now"** - Trigger vulnerability scan
- **"Refresh Results"** - Reload latest results

## Data Formats

### fingerprint.json (Input)
```json
{
  "scan_metadata": {
    "hostname": "workstation-01",
    "timestamp": "2026-01-16T10:30:00Z"
  },
  "installed_software": [
    {
      "name": "PyCharm",
      "version": "2023.1.5",
      "vendor": "JetBrains",
      "install_date": "2023-02-15"
    }
  ]
}
```

### .vck Files (Vulnerability Checks)
```xml
<?xml version="1.0"?>
<vulnerability_check>
  <metadata>
    <product_name>PyCharm</product_name>
    <vendor>JetBrains</vendor>
  </metadata>
  <vulnerabilities>
    <vulnerability>
      <cve_id>CVE-2023-1234</cve_id>
      <severity>9.8</severity>
      <vulnerable_versions>
        <max_version>2023.2.0</max_version>
      </vulnerable_versions>
    </vulnerability>
  </vulnerabilities>
</vulnerability_check>
```

### scan_results.json (Output)
```json
{
  "scan_id": "SCAN-20260118094347",
  "timestamp": "2026-01-18T09:43:47Z",
  "results": [
    {
      "software": "PyCharm",
      "installed": "2023.1.5",
      "status": "VULNERABLE",
      "cve": "CVE-2023-1234",
      "severity": "9.8",
      "solution": "Update PyCharm to 2023.2.1 or higher"
    }
  ]
}
```

### scan_engine.log (Activity Log)
```
[2026-01-18 15:13:47] INFO - Scan Started
[2026-01-18 15:13:47] INFO - Found 5 products to check.
[2026-01-18 15:13:47] WARNING - MATCH: PyCharm 2023.1.5 < 2023.2.0. Status: VULNERABLE. CVE: CVE-2023-1234
[2026-01-18 15:13:47] INFO - Scan Completed. Report saved to /Users/apatle/scan-engine/data/scan_results.json
```

## Version Comparison Logic

The engine uses Python's `packaging.version` library for PEP 440-compliant comparisons:

### Examples:
```python
from packaging import version

# Correct comparisons
version.parse("2023.1.5") < version.parse("2023.2.0")    # True
version.parse("3.9.2") < version.parse("3.11.0")         # True
version.parse("20.10.5") < version.parse("24.0.0")       # True

# Pre-release handling
version.parse("1.0.0") < version.parse("1.0.0-beta")     # False (beta is pre-release)
```

### Vulnerability Determination:
```
If installed_version < vulnerable_max_version:
    Status = VULNERABLE
Else:
    Status = SECURE
```

## Running Tests

### Test the Scan Engine Directly
```bash
python3 -c "
from app.scan_engine import VulnerabilityScanEngine
engine = VulnerabilityScanEngine()
engine.run_scan()
"
```

### Test the API (with Flask running)
```bash
# In another terminal:
python3 test_api.py
```

### Manual API Testing
```bash
# Trigger scan
curl -X POST http://127.0.0.1:5000/api/scan

# Get results
curl http://127.0.0.1:5000/api/results

# Get summary
curl http://127.0.0.1:5000/api/summary

# Get logs
curl http://127.0.0.1:5000/api/logs

# Get status
curl http://127.0.0.1:5000/api/status
```

## Workflow

### 1. System Fingerprinting
The system captures installed software in `data/fingerprint.json`:
- PyCharm 2023.1.5
- VS Code 1.85.0
- Python 3.9.2
- Node.js 18.12.0
- Docker 20.10.5

### 2. Dashboard Access
User opens http://127.0.0.1:5000 in browser

### 3. Trigger Scan
User clicks "Scan Now" button

### 4. Scan Execution
Engine performs the following:
1. Loads fingerprint.json
2. Iterates through each software item
3. For each software:
   - Searches for matching .vck file
   - Parses XML vulnerability data
   - Compares installed version with vulnerable_max_version
   - Logs the operation (DEBUG/WARNING/INFO)
   - Records result (VULNERABLE/SECURE/NOT_SCANNED)
4. Generates scan_results.json
5. Logs completion

### 5. Results Display
Dashboard updates with:
- Summary statistics (vulnerable count, severity scores)
- Results table with all scanned items
- Activity logs from scan_engine.log

## Sample Scan Results

```
Total Scanned: 5
Vulnerable:    3 (PyCharm, Python, Docker)
Secure:        1 (VS Code)
Not Scanned:   1 (Node.js - no .vck file)

Max Severity:  9.8 (CVE-2023-1234)
```

## Troubleshooting

### Issue: "Address already in use"
**Solution:** The Flask app is already running on port 5000
```bash
# Kill the process
lsof -ti:5000 | xargs kill -9

# Or use a different port by modifying run.py
app.run(host='127.0.0.1', port=5001)
```

### Issue: Missing dependencies
**Solution:** Install requirements
```bash
python3 -m pip install Flask packaging
```

### Issue: VCK files not found
**Solution:** Ensure XML files are in `Content/` folder
```bash
ls -la /Users/apatle/scan-engine/Content/
```

### Issue: Fingerprint not loading
**Solution:** Check `data/fingerprint.json` exists and is valid JSON
```bash
cat /Users/apatle/scan-engine/data/fingerprint.json | python3 -m json.tool
```

## Performance Notes

- Single scan typically completes in < 1 second
- Logging adds minimal overhead
- Dashboard updates in real-time
- Results cached in memory and on disk

## Security Considerations

- All file operations use absolute paths to prevent directory traversal
- XML parsing uses ElementTree (secure against XXE)
- Version comparisons validated against PEP 440
- Logging sanitizes output

## Next Steps / Future Enhancements

1. **Database Integration** - Store scan history
2. **Authentication** - User login and role-based access
3. **Scheduled Scans** - Automated periodic scanning
4. **Notifications** - Email/Slack alerts for vulnerabilities
5. **Report Generation** - PDF/Excel export
6. **Custom Rules** - GUI for creating vulnerability rules
7. **CVSS Database** - Integration with official CVE databases
8. **Multi-target** - Support for multiple systems

## Support

For issues or questions:
1. Check the logs: `tail -f scan_engine.log`
2. Verify data files are valid JSON/XML
3. Ensure all dependencies are installed
4. Check port availability (5000)

---

**Version**: 1.0
**Created**: January 18, 2026
**Status**: Production Ready ✅
