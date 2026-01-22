# Comms
# Function: Comms with PrusaLink API to manage printer sessions.
# Author: Nishal
# Last Modified: 22-12-25 by Nishal

import requests
import os

PRINTER_IP = "172.24.200.91"
PRUSALINK_API = os.getenv("PRUSALINK_API")
if not PRUSALINK_API:
    raise ValueError("PRUSALINK_API_KEY environment variable not set")

HEADERS = {
    "X-Api-Key": PRUSALINK_API,           # your API key constant
}


Base_URL = f"http://{PRINTER_IP}/api/v1"

def pause_printer():
    msg = {
        "action": "pause"
    }

    response = requests.post(f"{Base_URL}/job", headers=HEADERS, json=msg)
    
    if response.status_code == 204:
        print(f"[INFO] Printer {PRINTER_IP[-1]} paused successfully.")
    else:
        print(f"[ERROR] Failed to pause printer {PRINTER_IP[-1]}. Status Code: {response.status_code}, Response: {response.text}")
    
    return response.status_code == 204

def resume_printer():
    msg = {
        "action": "resume"
    }

    response = requests.post(f"{Base_URL}/job", headers=HEADERS, json=msg)
    
    if response.status_code == 204:
        print(f"[INFO] Printer {PRINTER_IP[-1]} resumed successfully.")
    else:
        print(f"[ERROR] Failed to resume printer {PRINTER_IP[-1]}. Status Code: {response.status_code}, Response: {response.text}")

    return response.status_code == 204

def get_printer_layer():
    response = requests.get(f"{Base_URL}/status", headers=HEADERS)
    
    if response.status_code == 200:
        job_info = response.json()
        current_layer = job_info['printer']['axis_z']
        return current_layer
    else:
        print(f"[ERROR] Failed to get printer job info. Status Code: {response.status_code}, Response: {response.text}")
        return None
    
def capture_webcam(image_number):
    # Placeholder function for webcam capture logic
    print("[INFO] Capturing webcam image...")
    response = requests.get("http://172.24.200.81:8080/?action=snapshot")  # Webcam IP Address
    return response
    # Actual implementation would go here