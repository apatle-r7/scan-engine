// Global state
let isScanning = false;

// DOM Elements
const scanBtn = document.getElementById('scanBtn');
const refreshBtn = document.getElementById('refreshBtn');
const scanStatus = document.getElementById('scanStatus');
const clearLogsBtn = document.getElementById('clearLogsBtn');
const logsContent = document.getElementById('logsContent');
const lastUpdate = document.getElementById('lastUpdate');
const resultsTable = document.getElementById('resultsTable');
const tableBody = document.getElementById('tableBody');

// Event Listeners
document.addEventListener('DOMContentLoaded', () => {
    initializeUI();
    loadLatestResults();
    loadLogs();
});

scanBtn.addEventListener('click', triggerScan);
refreshBtn.addEventListener('click', () => {
    loadLatestResults();
    loadLogs();
});
clearLogsBtn.addEventListener('click', clearLogs);

/**
 * Initialize the UI with default states
 */
function initializeUI() {
    updateStatusIndicator('idle');
    scanBtn.disabled = false;
    refreshBtn.disabled = false;
}

/**
 * Update the status indicator
 */
function updateStatusIndicator(status, message = '') {
    scanStatus.className = 'status-indicator ' + status;
    
    switch(status) {
        case 'idle':
            scanStatus.textContent = 'Ready';
            break;
        case 'scanning':
            scanStatus.textContent = 'Scanning...';
            break;
        case 'success':
            scanStatus.textContent = message || 'Scan Complete';
            break;
        case 'error':
            scanStatus.textContent = message || 'Error';
            break;
    }
}

/**
 * Trigger a vulnerability scan
 */
async function triggerScan() {
    if (isScanning) return;
    
    isScanning = true;
    scanBtn.disabled = true;
    refreshBtn.disabled = true;
    updateStatusIndicator('scanning', 'Scanning...');
    
    try {
        const response = await fetch('/api/scan', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        const result = await response.json();
        
        if (result.success) {
            updateStatusIndicator('success', 'Scan Complete ✓');
            displayResults(result.data);
            loadLogs();
            loadSummary();
            showNotification('Scan completed successfully!', 'success');
        } else {
            updateStatusIndicator('error', 'Error');
            showNotification('Scan failed: ' + result.message, 'error');
        }
    } catch (error) {
        updateStatusIndicator('error', 'Error');
        console.error('Scan error:', error);
        showNotification('Error during scan: ' + error.message, 'error');
    } finally {
        isScanning = false;
        scanBtn.disabled = false;
        refreshBtn.disabled = false;
    }
}

/**
 * Load and display the latest scan results
 */
async function loadLatestResults() {
    try {
        const response = await fetch('/api/results');
        const result = await response.json();
        
        if (result.success && result.data) {
            displayResults(result.data);
            loadSummary();
        }
    } catch (error) {
        console.error('Error loading results:', error);
    }
}

/**
 * Display scan results in the table
 */
function displayResults(data) {
    const results = data.results || [];
    
    if (results.length === 0) {
        tableBody.innerHTML = '<tr class="empty-row"><td colspan="7">No results available</td></tr>';
        return;
    }
    
    tableBody.innerHTML = '';
    
    results.forEach(result => {
        const row = document.createElement('tr');
        const statusBadgeClass = result.status.toLowerCase().replace('_', '-');
        const cveDisplay = result.cve ? `<span class="cve-text">${result.cve}</span>` : 'N/A';
        const severityDisplay = result.severity !== 'N/A' ? result.severity : '-';
        
        row.innerHTML = `
            <td><strong>${escapeHtml(result.software)}</strong></td>
            <td>${escapeHtml(result.installed)}</td>
            <td>${escapeHtml(result.vendor || 'Unknown')}</td>
            <td><span class="status-badge ${statusBadgeClass}">${result.status}</span></td>
            <td>${cveDisplay}</td>
            <td>${severityDisplay}</td>
            <td>${escapeHtml(result.solution || '-')}</td>
        `;
        
        tableBody.appendChild(row);
    });
    
    // Update last update time
    updateLastUpdateTime();
}

/**
 * Load and display activity logs
 */
async function loadLogs() {
    try {
        const response = await fetch('/api/logs');
        const result = await response.json();
        
        const logs = result.logs || [];
        if (logs.length === 0) {
            logsContent.textContent = 'No logs available yet.';
        } else {
            logsContent.textContent = logs.join('');
            // Scroll to bottom
            logsContent.scrollTop = logsContent.scrollHeight;
        }
    } catch (error) {
        console.error('Error loading logs:', error);
        logsContent.textContent = 'Error loading logs: ' + error.message;
    }
}

/**
 * Load and display summary statistics
 */
async function loadSummary() {
    try {
        const response = await fetch('/api/summary');
        const result = await response.json();
        
        if (result.summary) {
            document.getElementById('totalScanned').textContent = result.summary.total_scanned;
            document.getElementById('vulnerableCount').textContent = result.summary.vulnerable;
            document.getElementById('secureCount').textContent = result.summary.secure;
            document.getElementById('maxSeverity').textContent = result.summary.max_severity.toFixed(1);
        }
    } catch (error) {
        console.error('Error loading summary:', error);
    }
}

/**
 * Clear logs (UI only, doesn't delete the file)
 */
function clearLogs() {
    logsContent.textContent = 'Logs cleared.';
}

/**
 * Update the last update timestamp
 */
function updateLastUpdateTime() {
    const now = new Date();
    const timeString = now.toLocaleTimeString('en-US', {
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit'
    });
    lastUpdate.textContent = timeString;
}

/**
 * Show a notification message
 */
function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 20px;
        border-radius: 8px;
        background: ${type === 'success' ? '#d4edda' : type === 'error' ? '#f8d7da' : '#d1ecf1'};
        color: ${type === 'success' ? '#155724' : type === 'error' ? '#721c24' : '#0c5460'};
        border: 1px solid ${type === 'success' ? '#c3e6cb' : type === 'error' ? '#f5c6cb' : '#bee5eb'};
        z-index: 1000;
        animation: slideIn 0.3s ease;
    `;
    
    document.body.appendChild(notification);
    
    // Auto remove after 5 seconds
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => notification.remove(), 300);
    }, 5000);
}

/**
 * Escape HTML special characters
 */
function escapeHtml(text) {
    if (!text) return '';
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

/**
 * Add slide animation styles
 */
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);
