import json
import logging
import xml.etree.ElementTree as ET
from pathlib import Path
from datetime import datetime, timezone
from packaging import version
import os

class VulnerabilityScanEngine:
    """
    Core vulnerability scanning engine that compares installed software
    against vulnerability check files (.vck files).
    """
    
    def __init__(self, base_path="/Users/apatle/scan-engine"):
        self.base_path = Path(base_path)
        self.data_path = self.base_path / "data"
        self.content_path = self.base_path / "Content"
        self.output_path = self.base_path / "data"
        
        # Configure logging
        self.logger = self._setup_logging()
        self.scan_id = None
        self.results = []
        
    def _setup_logging(self):
        """Configure logging to both file and console."""
        log_file = self.base_path / "scan_engine.log"
        
        logger = logging.getLogger("VulnerabilityScanEngine")
        logger.setLevel(logging.DEBUG)
        
        # Clear existing handlers
        logger.handlers = []
        
        # File handler
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # Formatter
        formatter = logging.Formatter(
            '[%(asctime)s] %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
        return logger
    
    def load_fingerprint(self):
        """Load the system fingerprint from fingerprint.json."""
        fingerprint_file = self.data_path / "fingerprint.json"
        
        if not fingerprint_file.exists():
            self.logger.error(f"Fingerprint file not found: {fingerprint_file}")
            return None
        
        try:
            self.logger.debug(f"Loading Fingerprint from {fingerprint_file}")
            with open(fingerprint_file, 'r') as f:
                data = json.load(f)
            
            software_list = data.get('installed_software', [])
            self.logger.info(f"Found {len(software_list)} products to check.")
            
            return software_list
        except Exception as e:
            self.logger.error(f"Failed to load fingerprint: {str(e)}")
            return None
    
    def load_vck_file(self, vck_file_path):
        """Parse a .vck file (XML format) and extract vulnerability information."""
        try:
            self.logger.debug(f"Parsing VCK file: {vck_file_path}")
            tree = ET.parse(vck_file_path)
            root = tree.getroot()
            
            vck_data = {
                'product_name': root.find('metadata/product_name').text,
                'vendor': root.find('metadata/vendor').text,
                'vulnerabilities': []
            }
            
            vulnerabilities = root.findall('vulnerabilities/vulnerability')
            for vuln in vulnerabilities:
                vuln_info = {
                    'cve_id': vuln.find('cve_id').text,
                    'title': vuln.find('title').text,
                    'severity': vuln.find('severity').text,
                    'description': vuln.find('description').text,
                    'max_version': vuln.find('vulnerable_versions/max_version').text,
                    'solution': vuln.find('solution').text
                }
                vck_data['vulnerabilities'].append(vuln_info)
            
            return vck_data
        except Exception as e:
            self.logger.error(f"Failed to parse VCK file {vck_file_path}: {str(e)}")
            return None
    
    def compare_versions(self, installed_version, max_vulnerable_version):
        """
        Compare installed version against the maximum vulnerable version.
        Uses packaging.version for accurate version comparison.
        
        Returns: True if installed version is vulnerable (less than max_vulnerable_version)
        """
        try:
            installed = version.parse(installed_version)
            vulnerable_max = version.parse(max_vulnerable_version)
            
            # Check if installed version is less than the maximum vulnerable version
            return installed < vulnerable_max
        except Exception as e:
            self.logger.warning(f"Version comparison failed for {installed_version} vs {max_vulnerable_version}: {str(e)}")
            return False
    
    def scan_software(self, software_name, installed_version):
        """Scan a software product against its .vck file for vulnerabilities."""
        # Try to find matching VCK file
        vck_files = list(self.content_path.glob('*.vck'))
        
        self.logger.debug(f"Scanning {software_name} version {installed_version}")
        
        for vck_file in vck_files:
            vck_data = self.load_vck_file(vck_file)
            
            if not vck_data:
                continue
            
            # Check if product name matches (case-insensitive)
            if vck_data['product_name'].lower() == software_name.lower():
                self.logger.debug(f"Found matching VCK content for {software_name}")
                
                # Check each vulnerability
                for vuln in vck_data['vulnerabilities']:
                    if self.compare_versions(installed_version, vuln['max_version']):
                        self.logger.warning(
                            f"MATCH: {software_name} {installed_version} < {vuln['max_version']}. "
                            f"Status: VULNERABLE. CVE: {vuln['cve_id']}"
                        )
                        return {
                            'status': 'VULNERABLE',
                            'cve': vuln['cve_id'],
                            'severity': vuln['severity'],
                            'solution': vuln['solution']
                        }
                
                # No vulnerable version found
                self.logger.info(f"NO MATCH: {software_name} {installed_version} is not vulnerable to checked CVEs.")
                return {
                    'status': 'SECURE',
                    'cve': None,
                    'severity': '0.0',
                    'solution': 'No action required.'
                }
        
        # No VCK file found for this product
        self.logger.debug(f"No VCK content found for {software_name}. Marking as NOT_SCANNED.")
        return {
            'status': 'NOT_SCANNED',
            'cve': None,
            'severity': '0.0',
            'solution': 'No vulnerability data available.'
        }
    
    def run_scan(self):
        """Execute the full vulnerability scan."""
        self.logger.info("Scan Started")
        
        # Generate scan ID and timestamp
        self.scan_id = f"SCAN-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}"
        timestamp = datetime.now(timezone.utc).isoformat() + 'Z'
        
        # Load fingerprint
        software_list = self.load_fingerprint()
        if not software_list:
            self.logger.error("Failed to load fingerprint data. Aborting scan.")
            return False
        
        # Scan each software
        self.results = []
        for software in software_list:
            software_name = software['name']
            installed_version = software['version']
            
            scan_result = self.scan_software(software_name, installed_version)
            
            self.results.append({
                'software': software_name,
                'installed': installed_version,
                'vendor': software.get('vendor', 'Unknown'),
                'status': scan_result['status'],
                'cve': scan_result['cve'],
                'severity': scan_result['severity'],
                'solution': scan_result['solution']
            })
        
        # Generate and save report
        report = {
            'scan_id': self.scan_id,
            'timestamp': timestamp,
            'results': self.results
        }
        
        output_file = self.output_path / 'scan_results.json'
        try:
            with open(output_file, 'w') as f:
                json.dump(report, f, indent=2)
            self.logger.info(f"Scan Completed. Report saved to {output_file}")
        except Exception as e:
            self.logger.error(f"Failed to save scan report: {str(e)}")
            return False
        
        return True
    
    def get_results(self):
        """Return the latest scan results."""
        return self.results


if __name__ == "__main__":
    # Example usage
    engine = VulnerabilityScanEngine()
    engine.run_scan()
