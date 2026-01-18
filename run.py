#!/usr/bin/env python
"""
Vulnerability Scan Engine - Main Entry Point
Flask Web Application for Vulnerability Management
"""

import sys
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from app import app

if __name__ == '__main__':
    print("\n" + "="*60)
    print("Vulnerability Scan Engine - Flask Web Console")
    print("="*60)
    print("\nStarting Flask application...")
    print("Access the dashboard at: http://127.0.0.1:5000")
    print("\nPress CTRL+C to stop the server\n")
    
    # Run the Flask application
    app.run(debug=True, host='127.0.0.1', port=5000)
