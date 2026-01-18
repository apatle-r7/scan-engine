# Vulnerability Scan Engine - Quick Reference

## 🚀 Quick Start (30 seconds)

```bash
cd /Users/apatle/scan-engine
python3 -m pip install Flask packaging  # One-time setup
python3 run.py                          # Start the app
# Open: http://127.0.0.1:5000 in your browser
```

## 📋 Project Structure

```
scan-engine/
├── app/                          # Flask application
│   ├── __init__.py              # Routes & API
│   ├── scan_engine.py           # Scanning logic
│   ├── templates/               # Web UI
│   │   └── dashboard.html
│   └── static/                  # CSS & JavaScript
│       ├── style.css
│       └── script.js
├── data/                         # Data files
│   ├── fingerprint.json         # System inventory
│   └── scan_results.json        # Scan output
├── Content/                      # Vulnerability definitions
│   ├── PyCharm.vck
│   ├── VSCode.vck
│   ├── Python.vck
│   └── Docker.vck
├── run.py                        # Entry point
├── requirements.txt              # Dependencies
├── README.md                     # Full documentation
├── SETUP_GUIDE.md               # Detailed setup guide
├── test_api.py                  # API tests
└── scan_engine.log              # Activity log
```

## 🔍 Core Features

### Scan Engine (scan_engine.py)
- ✅ Load system fingerprint from JSON
- ✅ Parse vulnerability definitions from XML (.vck files)
- ✅ Compare versions using PEP 440 standard
- ✅ Match products and identify vulnerabilities
- ✅ Generate structured reports (JSON)
- ✅ Log all operations (DEBUG/INFO/WARNING levels)

### Flask Application (__init__.py)
- ✅ Web dashboard (http://127.0.0.1:5000)
- ✅ One-click scanning ("Scan Now" button)
- ✅ REST API endpoints
- ✅ Real-time results display
- ✅ Activity log viewer

### Web Dashboard
- ✅ Responsive, modern UI
- ✅ Summary statistics cards
- ✅ Dynamic results table
- ✅ Real-time scanning control
- ✅ Activity log streaming

## 🔗 API Endpoints

| Endpoint | Method | Purpose | Example |
|----------|--------|---------|---------|
| `/` | GET | Dashboard UI | http://127.0.0.1:5000 |
| `/api/scan` | POST | Trigger scan | `curl -X POST http://127.0.0.1:5000/api/scan` |
| `/api/results` | GET | Get results | `curl http://127.0.0.1:5000/api/results` |
| `/api/summary` | GET | Get stats | `curl http://127.0.0.1:5000/api/summary` |
| `/api/logs` | GET | Get logs | `curl http://127.0.0.1:5000/api/logs` |
| `/api/status` | GET | App status | `curl http://127.0.0.1:5000/api/status` |

## 📊 Sample Output

### Dashboard Summary
```
Total Scanned: 5
Vulnerable:    3
Secure:        1
Max Severity:  9.8
```

### Results Table
| Software | Version | Status | CVE | Severity | Solution |
|----------|---------|--------|-----|----------|----------|
| PyCharm | 2023.1.5 | VULNERABLE | CVE-2023-1234 | 9.8 | Update to 2023.2.1 |
| Python | 3.9.2 | VULNERABLE | CVE-2023-2345 | 8.1 | Update to 3.11.0 |
| Docker | 20.10.5 | VULNERABLE | CVE-2023-4567 | 8.8 | Update to 24.0.0 |
| VS Code | 1.85.0 | SECURE | - | - | No action |
| Node.js | 18.12.0 | NOT_SCANNED | - | - | No data |

### Activity Log
```
[2026-01-18 15:13:47] INFO - Scan Started
[2026-01-18 15:13:47] INFO - Found 5 products to check.
[2026-01-18 15:13:47] WARNING - MATCH: PyCharm 2023.1.5 < 2023.2.0. VULNERABLE
[2026-01-18 15:13:47] INFO - Scan Completed. Report saved.
```

## 🔄 Workflow

1. **User Access** → Opens http://127.0.0.1:5000
2. **Click "Scan Now"** → API POST /api/scan
3. **Engine Processes** → Loads fingerprint.json
4. **Compare Versions** → Against .vck files in Content/
5. **Log Operations** → Writes to scan_engine.log
6. **Generate Report** → Saves to scan_results.json
7. **Display Results** → Updates dashboard in real-time

## 📁 Data Files

### fingerprint.json (Input)
```json
{
  "installed_software": [
    {
      "name": "PyCharm",
      "version": "2023.1.5",
      "vendor": "JetBrains"
    }
  ]
}
```

### .vck Files (XML)
```xml
<vulnerability_check>
  <metadata>
    <product_name>PyCharm</product_name>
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

## 🛠️ Common Commands

### Start the application
```bash
cd /Users/apatle/scan-engine
python3 run.py
```

### Test the engine directly
```bash
python3 -c "
from app.scan_engine import VulnerabilityScanEngine
engine = VulnerabilityScanEngine()
engine.run_scan()
"
```

### View logs
```bash
tail -f scan_engine.log
```

### View scan results
```bash
cat data/scan_results.json | python3 -m json.tool
```

### Test API
```bash
python3 test_api.py
```

### Check dependencies
```bash
python3 -m pip list | grep -E "Flask|packaging"
```

## ✨ Key Technologies

- **Python 3.9+** - Core language
- **Flask 2.3** - Web framework
- **packaging 23.1** - Version comparison (PEP 440)
- **Jinja2** - Template engine
- **XML ElementTree** - VCK file parsing
- **Python logging** - Activity tracking
- **JSON** - Data serialization
- **CSS3/JavaScript** - Frontend

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| Port 5000 in use | `lsof -ti:5000 \| xargs kill -9` |
| Dependencies missing | `python3 -m pip install Flask packaging` |
| File not found | Verify `/Users/apatle/scan-engine/` path |
| JSON parse error | Check `data/fingerprint.json` validity |
| XML parse error | Check VCK files in `Content/` folder |
| No results | Run scan with "Scan Now" button first |

## 📈 Scan Results Interpretation

### Status Values
- **VULNERABLE** - Software version is below max_version in VCK file
- **SECURE** - Software version is at or above max_version
- **NOT_SCANNED** - No VCK file found for this software

### Severity Scores (CVSS)
- 0.0 = No vulnerability
- 1.0-3.9 = Low
- 4.0-6.9 = Medium
- 7.0-8.9 = High
- 9.0-10.0 = Critical

## 🎯 Version Comparison Logic

```
If installed_version < vulnerable_max_version:
    → Status = VULNERABLE (needs update)
Else:
    → Status = SECURE (no action needed)
```

Uses `packaging.version.Version` for PEP 440 compliance:
- Handles semantic versioning (2023.1.5)
- Supports pre-release versions (1.0.0-beta)
- Correctly interprets version precedence

## 📚 Documentation

- **README.md** - Full project documentation
- **SETUP_GUIDE.md** - Detailed setup and configuration
- **QUICK_REFERENCE.md** - This file

## ✅ Testing Checklist

- [x] Flask app starts correctly
- [x] Dashboard loads at http://127.0.0.1:5000
- [x] Scan engine initializes successfully
- [x] fingerprint.json loads correctly
- [x] .vck files parse without errors
- [x] Version comparison works accurately
- [x] Scan completes and generates results
- [x] API endpoints respond correctly
- [x] Logs are created and populated
- [x] Dashboard displays results correctly

---

**Version**: 1.0 | **Date**: January 18, 2026 | **Status**: ✅ Production Ready
