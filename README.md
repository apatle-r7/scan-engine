# Vulnerability Scan Engine

A comprehensive Security Scan Engine integrated with a Flask Web Console for centralized vulnerability management.

## Project Structure

```
scan-engine/
├── app/
│   ├── __init__.py           # Flask app initialization and routes
│   ├── scan_engine.py        # Core vulnerability scanning logic
│   ├── templates/
│   │   └── dashboard.html    # Web UI dashboard
│   └── static/
│       ├── style.css         # Dashboard styling
│       └── script.js         # Frontend interactivity
├── data/
│   ├── fingerprint.json      # System state/installed software
│   └── scan_results.json     # Latest scan results (generated)
├── Content/
│   ├── PyCharm.vck           # PyCharm vulnerability definitions
│   ├── VSCode.vck            # VS Code vulnerability definitions
│   ├── Python.vck            # Python vulnerability definitions
│   └── Docker.vck            # Docker vulnerability definitions
├── scan_engine.log           # Activity logs
├── requirements.txt          # Python dependencies
├── run.py                    # Application entry point
└── README.md                 # This file
```

## Features

### 🔍 Core Scanning Engine
- **Version Comparison**: Uses `packaging.version` for accurate version correlation
- **Fingerprint Analysis**: Parses installed software from `fingerprint.json`
- **Vulnerability Matching**: Compares against `.vck` (Vulnerability Check) XML files
- **Comprehensive Logging**: Detailed activity logs in `scan_engine.log`

### 🖥️ Flask Web Console
- **Interactive Dashboard**: Real-time vulnerability status display
- **One-Click Scanning**: "Scan Now" button to trigger security assessments
- **Dynamic Results Table**: Shows software status, CVE IDs, severity scores, and solutions
- **Summary Statistics**: Quick overview of vulnerable vs. secure systems
- **Activity Monitor**: Real-time log streaming from the scan engine

### 📊 Reporting
- **Structured Output**: JSON-based `scan_results.json` for easy integration
- **Severity Scoring**: CVSS-based severity ratings for prioritization
- **Actionable Solutions**: Recommended fixes for each vulnerability

## Installation

1. **Clone/Set up the project**
   ```bash
   cd /Users/apatle/scan-engine
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify structure**
   - Ensure `data/fingerprint.json` exists with installed software list
   - Verify `.vck` files are present in the `Content/` directory

## Usage

### Start the Application
```bash
python run.py
```

The Flask server will start on `http://127.0.0.1:5000`

### Access the Dashboard
Open your web browser and navigate to:
```
http://127.0.0.1:5000
```

### Run a Scan
1. Click the **"Scan Now"** button on the dashboard
2. The engine will:
   - Load the fingerprint data
   - Compare against all `.vck` files
   - Generate a scan report
   - Display results in the web UI

### View Results
- **Summary Section**: Vulnerable vs. Secure software counts
- **Results Table**: Detailed information for each scanned product
- **Activity Logs**: Real-time execution trace

## Data Files

### fingerprint.json
Contains the system inventory with installed software:
```json
{
  "scan_metadata": {...},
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

### .vck Files (Vulnerability Check)
XML-based vulnerability definitions:
```xml
<?xml version="1.0"?>
<vulnerability_check>
  <metadata>
    <product_name>PyCharm</product_name>
    ...
  </metadata>
  <vulnerabilities>
    <vulnerability>
      <cve_id>CVE-2023-1234</cve_id>
      <severity>9.8</severity>
      <vulnerable_versions>
        <max_version>2023.2.0</max_version>
      </vulnerable_versions>
      ...
    </vulnerability>
  </vulnerabilities>
</vulnerability_check>
```

### scan_results.json
Generated after each scan:
```json
{
  "scan_id": "SCAN-20260116120004",
  "timestamp": "2026-01-16T12:00:04Z",
  "results": [
    {
      "software": "PyCharm",
      "installed": "2023.1.5",
      "status": "VULNERABLE",
      "cve": "CVE-2023-1234",
      "severity": "9.8",
      "solution": "Update PyCharm to 2023.2.1 or higher."
    }
  ]
}
```

### scan_engine.log
Activity log with timestamps and operations:
```
[2026-01-16 12:00:01] INFO - Scan Started
[2026-01-16 12:00:02] DEBUG - Loading Fingerprint from data/fingerprint.json
[2026-01-16 12:00:02] INFO - Found 5 products to check.
[2026-01-16 12:00:03] WARNING - MATCH: PyCharm 2023.1.5 < 2023.2.0. Status: VULNERABLE.
...
```

## API Endpoints

### `POST /api/scan`
Trigger a vulnerability scan.

**Response:**
```json
{
  "success": true,
  "message": "Scan completed successfully",
  "data": { "scan_id": "...", "results": [...] }
}
```

### `GET /api/results`
Retrieve the latest scan results.

### `GET /api/summary`
Get summary statistics from the latest scan.

### `GET /api/logs`
Retrieve recent log entries.

### `GET /api/status`
Check application status and configuration.

## Version Comparison Logic

The engine uses `packaging.version.Version` for accurate comparisons:

- Handles semantic versioning (e.g., `2023.1.5`)
- Supports pre-release versions (e.g., `2023.2.0-beta`)
- Correctly interprets version precedence per PEP 440

**Vulnerability Logic:**
- If `installed_version < vulnerable_max_version` → **VULNERABLE**
- If `installed_version >= vulnerable_max_version` → **SECURE**

## Sample Output

### Dashboard Summary
```
Total Scanned: 5
Vulnerable: 2
Secure: 3
Max Severity: 9.8
```

### Results Table Example
| Software | Version | Status | CVE | Severity | Solution |
|----------|---------|--------|-----|----------|----------|
| PyCharm | 2023.1.5 | VULNERABLE | CVE-2023-1234 | 9.8 | Update to 2023.2.1 |
| Python | 3.9.2 | VULNERABLE | CVE-2023-2345 | 8.1 | Update to 3.11.0 |
| VS Code | 1.85.0 | SECURE | - | - | No action needed |

## Development Milestones

- ✅ Flask project initialization and structure
- ✅ Scan engine development with version comparison logic
- ✅ Python logging configuration
- ✅ JSON fingerprint parsing and XML VCK file handling
- ✅ Web UI with interactive dashboard
- ✅ API endpoints for scan control and result retrieval
- ✅ Synthetic data for testing and demonstration

## Technology Stack

- **Backend**: Python 3, Flask 2.3
- **Templating**: Jinja2
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Data Format**: JSON, XML
- **Version Handling**: packaging library (PEP 440 compliant)
- **Logging**: Python logging module

## Requirements

- Python 3.7+
- Flask 2.3+
- packaging 23.1+

See `requirements.txt` for the complete list.

## Future Enhancements

- Database integration for scan history
- User authentication and role-based access
- Scheduled automated scans
- Email notifications for critical vulnerabilities
- Integration with CVSS score database
- Export reports (PDF, Excel)
- Custom vulnerability rules editor

## License

This project is part of an internship assignment for building a comprehensive vulnerability management system.
Learnt how InsightVM does comparative analysis amongst .vck files and fingerprinted reports.

---

**Version**: 1.0
**Last Updated**: January 16, 2026
