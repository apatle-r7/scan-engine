#!/usr/bin/env python3
"""
Test script for the Vulnerability Scan Engine Flask API
"""

import requests
import json
import time

BASE_URL = "http://127.0.0.1:5000"

def test_app():
    print("\n" + "="*60)
    print("Vulnerability Scan Engine - API Tests")
    print("="*60 + "\n")
    
    # Test 1: Check app status
    print("1. Testing app status endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/api/status")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Test 2: Trigger a scan
    print("\n2. Triggering a vulnerability scan...")
    try:
        response = requests.post(f"{BASE_URL}/api/scan")
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   Success: {data.get('success')}")
        print(f"   Message: {data.get('message')}")
        if data.get('data'):
            print(f"   Scan ID: {data['data'].get('scan_id')}")
            print(f"   Results: {len(data['data'].get('results', []))} items")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Test 3: Get scan results
    print("\n3. Retrieving scan results...")
    try:
        response = requests.get(f"{BASE_URL}/api/results")
        print(f"   Status: {response.status_code}")
        data = response.json()
        if data.get('data'):
            results = data['data'].get('results', [])
            print(f"   Found {len(results)} scanned items:")
            for result in results[:3]:  # Show first 3
                print(f"     - {result['software']}: {result['status']}")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Test 4: Get summary
    print("\n4. Retrieving scan summary...")
    try:
        response = requests.get(f"{BASE_URL}/api/summary")
        print(f"   Status: {response.status_code}")
        data = response.json()
        if data.get('summary'):
            summary = data['summary']
            print(f"   Total scanned: {summary.get('total_scanned')}")
            print(f"   Vulnerable: {summary.get('vulnerable')}")
            print(f"   Secure: {summary.get('secure')}")
            print(f"   Max severity: {summary.get('max_severity')}")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Test 5: Get logs
    print("\n5. Retrieving activity logs...")
    try:
        response = requests.get(f"{BASE_URL}/api/logs")
        print(f"   Status: {response.status_code}")
        data = response.json()
        logs = data.get('logs', [])
        print(f"   Found {len(logs)} log entries")
        if logs:
            print(f"   Last entry: {logs[-1][:80]}...")
    except Exception as e:
        print(f"   Error: {e}")
    
    print("\n" + "="*60)
    print("API Tests Completed")
    print("="*60 + "\n")

if __name__ == "__main__":
    test_app()
