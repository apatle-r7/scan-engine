from flask import Flask, render_template, jsonify, request
from pathlib import Path
import json
from datetime import datetime
from app.scan_engine import VulnerabilityScanEngine

app = Flask(__name__, template_folder='templates', static_folder='static')

# Initialize scan engine
BASE_PATH = Path(__file__).parent.parent
scan_engine = VulnerabilityScanEngine(str(BASE_PATH))

# Store the latest scan results in memory
latest_results = None


@app.route('/')
def dashboard():
    """Render the main dashboard page."""
    return render_template('dashboard.html')


@app.route('/api/scan', methods=['POST'])
def trigger_scan():
    """
    API endpoint to trigger a vulnerability scan.
    Returns the scan results as JSON.
    """
    global latest_results
    
    try:
        # Run the scan
        success = scan_engine.run_scan()
        
        if not success:
            return jsonify({
                'success': False,
                'message': 'Scan failed. Check logs for details.'
            }), 500
        
        # Load the generated scan results
        results_file = BASE_PATH / 'data' / 'scan_results.json'
        with open(results_file, 'r') as f:
            latest_results = json.load(f)
        
        return jsonify({
            'success': True,
            'message': 'Scan completed successfully',
            'data': latest_results
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error during scan: {str(e)}'
        }), 500


@app.route('/api/results', methods=['GET'])
def get_results():
    """
    API endpoint to retrieve the latest scan results.
    """
    results_file = BASE_PATH / 'data' / 'scan_results.json'
    
    if not results_file.exists():
        return jsonify({
            'success': False,
            'message': 'No scan results available. Run a scan first.',
            'data': None
        }), 404
    
    try:
        with open(results_file, 'r') as f:
            data = json.load(f)
        return jsonify({
            'success': True,
            'data': data
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error reading results: {str(e)}',
            'data': None
        }), 500


@app.route('/api/status', methods=['GET'])
def get_status():
    """
    API endpoint to check application status.
    """
    log_file = BASE_PATH / 'scan_engine.log'
    has_logs = log_file.exists()
    
    return jsonify({
        'status': 'running',
        'timestamp': datetime.now().isoformat(),
        'has_logs': has_logs,
        'base_path': str(BASE_PATH)
    })


@app.route('/api/logs', methods=['GET'])
def get_logs():
    """
    API endpoint to retrieve recent log entries.
    """
    log_file = BASE_PATH / 'scan_engine.log'
    
    if not log_file.exists():
        return jsonify({
            'logs': []
        })
    
    try:
        with open(log_file, 'r') as f:
            lines = f.readlines()
        
        # Return last 50 lines
        recent_logs = lines[-50:] if len(lines) > 50 else lines
        
        return jsonify({
            'logs': recent_logs
        })
    except Exception as e:
        return jsonify({
            'logs': [f'Error reading logs: {str(e)}']
        })


@app.route('/api/summary', methods=['GET'])
def get_summary():
    """
    API endpoint to get a summary of the latest scan.
    """
    results_file = BASE_PATH / 'data' / 'scan_results.json'
    
    if not results_file.exists():
        return jsonify({
            'summary': None,
            'message': 'No scan data available'
        })
    
    try:
        with open(results_file, 'r') as f:
            data = json.load(f)
        
        results = data.get('results', [])
        
        # Calculate summary statistics
        vulnerable_count = sum(1 for r in results if r['status'] == 'VULNERABLE')
        secure_count = sum(1 for r in results if r['status'] == 'SECURE')
        not_scanned_count = sum(1 for r in results if r['status'] == 'NOT_SCANNED')
        
        # Calculate severity
        max_severity = 0
        for r in results:
            if r['status'] == 'VULNERABLE':
                try:
                    max_severity = max(max_severity, float(r['severity']))
                except ValueError:
                    pass
        
        return jsonify({
            'summary': {
                'scan_id': data.get('scan_id'),
                'timestamp': data.get('timestamp'),
                'total_scanned': len(results),
                'vulnerable': vulnerable_count,
                'secure': secure_count,
                'not_scanned': not_scanned_count,
                'max_severity': max_severity
            }
        })
    except Exception as e:
        return jsonify({
            'summary': None,
            'message': f'Error processing scan data: {str(e)}'
        })


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({
        'error': 'Not found',
        'message': 'The requested resource does not exist'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({
        'error': 'Internal server error',
        'message': 'An unexpected error occurred'
    }), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
