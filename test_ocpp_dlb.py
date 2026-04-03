#!/usr/bin/env python3
"""
Simple Python test commands for OCPP DLB control.

This script demonstrates how to test DLB (Dynamic Load Balancing) control via OCPP API.
It sends HTTP requests to the cloud API to set DLB profiles for different modes (Hybrid vs PV).

Requirements:
- Python 3
- requests library (pip install requests)

Usage:
1. Set your device code and API credentials.
2. Run the script to test DLB control.

Note: This is a simulation based on the Android app's API calls.
Replace placeholders with actual values.
"""

import requests
import json

# Base URL from the app
BASE_URL = "http://zndq.zjbeny.com:8089/ChargePile/"

# Replace with your actual device code
DEVICE_CODE = "YOUR_DEVICE_CODE"

# API credentials (if required)
HEADERS = {
    'Content-Type': 'application/json',
    # Add authentication headers if needed
    # 'Authorization': 'Bearer YOUR_TOKEN'
}

def set_dlb_profile(enable_dlb, normal_enable, normal_current, night_enable, night_start, night_stop, pv_current, overload, app_config, transfer_interval, data_transfer_enable):
    """
    Send POST request to set DLB profile.
    """
    endpoint = f"{BASE_URL}setDLBProfile"  # Assuming this is the endpoint

    payload = {
        "deviceCode": DEVICE_CODE,
        "dlbEnable": enable_dlb,
        "dlbNormalEnable": normal_enable,
        "dlbNormalCurrent": normal_current,
        "dlbNightEnable": night_enable,
        "dlbNightStart": night_start,
        "dlbNightStop": night_stop,
        "dlbPvCurrent": pv_current,
        "dlbOverload": overload,
        "dlbAppConfig": app_config,
        "dlbTransferInterval": transfer_interval,
        "dlbDataTransferEnable": data_transfer_enable
    }

    try:
        response = requests.post(endpoint, json=payload, headers=HEADERS)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.json()
    except Exception as e:
        print(f"Error: {e}")
        return None

def get_dlb_latest_data():
    """
    Send GET request to get latest DLB data.
    """
    endpoint = f"{BASE_URL}getDLBLatestData"  # Assuming this is the endpoint

    params = {
        "deviceCode": DEVICE_CODE
    }

    try:
        response = requests.get(endpoint, params=params, headers=HEADERS)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.json()
    except Exception as e:
        print(f"Error: {e}")
        return None

def test_hybrid_mode():
    """
    Test setting DLB for Hybrid mode (daytime, higher current).
    """
    print("Testing Hybrid Mode DLB Settings...")
    # Example parameters for Hybrid mode
    set_dlb_profile(
        enable_dlb="1",  # Enable DLB
        normal_enable="1",  # Enable normal mode
        normal_current="32",  # Higher current for hybrid
        night_enable="0",  # Disable night mode
        night_start="22:00",
        night_stop="06:00",
        pv_current="16",  # PV current
        overload="40",  # Overload threshold
        app_config="1",
        transfer_interval="300",  # 5 minutes
        data_transfer_enable="1"
    )

def test_pv_mode():
    """
    Test setting DLB for PV mode (based on sunlight).
    """
    print("Testing PV Mode DLB Settings...")
    # Example parameters for PV mode
    set_dlb_profile(
        enable_dlb="1",  # Enable DLB
        normal_enable="0",  # Disable normal, use PV
        normal_current="16",  # Lower current
        night_enable="1",  # Enable night mode if needed
        night_start="18:00",  # Earlier night start for PV
        night_stop="06:00",
        pv_current="32",  # Higher PV current
        overload="35",  # Adjusted overload
        app_config="1",
        transfer_interval="300",
        data_transfer_enable="1"
    )

def test_get_dlb_data():
    """
    Test getting current DLB data.
    """
    print("Getting Current DLB Data...")
    get_dlb_latest_data()

if __name__ == "__main__":
    print("OCPP DLB Control Test")
    print("=" * 50)

    # Test getting current data
    test_get_dlb_data()

    # Test Hybrid mode
    test_hybrid_mode()

    # Test PV mode
    test_pv_mode()

    print("\nTest completed. Check responses above to see if DLB control via OCPP is possible.")