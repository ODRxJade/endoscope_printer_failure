### Capture Frames ###
# Function: To take images from the raspberry pi camera webserver named jaden.local 
#            and save them in a folder structure that increments with each session.
#
# Usage: "python capture_frames.py" into command line when printing
#
# Author: Jaden and Nishal
# Last Modified: 22-12-25 by Nishal
# Version: 1.1

import requests
import os
import time
import Comms

# === Setup ===
# Customizable parameters
ENDO_PERIOD = 2             # seconds between endoscope captures
WEB_PERIOD = 120            # seconds between webcam captures
FRAMERATE = 1/ENDO_PERIOD   # frames per second for endoscope
PRINTER_ID = 1              # ID for the printer being used
WAIT_BUFFER = 3             # seconds to wait before starting capture
ENDO_PATH = "images/endo"
WEB_PATH = "images/web"

# Printer and API setup
PRINTER_IP = "172.24.200.91"
PRUSALINK_API = os.getenv("PRUSALINK_API_KEY")
if not PRUSALINK_API:
    raise ValueError("PRUSALINK_API_KEY environment variable not set")

Base_URL = f"http://{PRINTER_IP}/api"  

# Create necessary directories
os.makedirs(ENDO_PATH, exist_ok=True)
os.makedirs(WEB_PATH, exist_ok=True)
index_folder = "footage_index.txt"

# 1. Read or initialize folder index
if os.path.exists(index_folder):
    with open(index_folder, "r") as f:
        image_folder = int(f.read().strip()) + 1
else:
    image_folder = 1

# Update the index file
with open(index_folder, "w") as f:
    f.write(str(image_folder))

# Create a new folder for the current capture session

# os.makedirs(f"{ENDO_PATH}/footage_{image_folder}", exist_ok=True)  # Endoscope - Disable for now. TODO
os.makedirs(f"{WEB_PATH}/footage_{image_folder}", exist_ok=True)

Imageindex = 0 # Initialize count frames

#=== Continuous capture loop ===
try:
    while True:
        # 2. Capture image
        #response = requests.get("http://jaden:8080/?action=snapshot")  #Endopscope IP Address
        response = requests.get("http://172.24.200.81:8080/?action=snapshot")  # Webcam IP Address

        # 3. Save image if response is okay
        if response.status_code == 200:
            filename = f"image_{Imageindex}.jpg"
            filepath = os.path.join(f"images/footage_{image_folder}", f"footage_{image_folder}_{filename}")

            with open(filepath, "wb") as f:
                f.write(response.content)

            print(f"[INFO] Saved: {filename}")
        else:
            print(f"[ERROR] Failed to capture image {image_folder}")

        # 4. Increment and wait
        Imageindex += 1
        time.sleep(1)  # Capture every 1 second

except KeyboardInterrupt:
    print("\n[INFO] Capture stopped by user.")


### Continuous capture loop ###

# try:
#     while True:

#         # ### Capture Endoscope Image ###
#         # response = requests.get("http://jaden:8080/?action=snapshot")  #Endopscope IP Address

#         # if response.status_code == 200:
#         #         filename = f"image_{Imageindex}.jpg"
#         #         filepath = os.path.join(f"{ENDO_PATH}/footage_{image_folder}", f"footage_{image_folder}_{filename}")

#         #         with open(filepath, "wb") as f:
#         #             f.write(response.content)

#         #         print(f"[INFO] Saved Endoscope Image: {filename}")
#         #     else:
#         #         print(f"[ERROR] Failed to capture endoscope image {image_folder}")

#         if int(Imageindex / FRAMERATE) % WEB_PERIOD == 0:

#             status = pause_printer()

#             if status is False:
#                 print(f"[ERROR] Skipping webcam capture due to failure in pausing printer.\nTime of error: {int(Imageindex / FRAMERATE)} mins")
#                 Imageindex += 1
#                 continue
#             else:
#                 ### Capture Webcam Image ###
#                 response = requests.get(f"http://172.24.200.8{PRINTER_ID}:8080/?action=snapshot")  # Webcam IP Address

#                 if response.status_code == 200:
#                     filename = f"image_{Imageindex}.jpg"
#                     filepath = os.path.join(f"{WEB_PATH}/footage_{image_folder}", f"footage_{image_folder}_{filename}")

#                     with open(filepath, "wb") as f:
#                         f.write(response.content)

#                     print(f"[INFO] Saved Webcam Image: {filename}")
#                 else:
#                     print(f"[ERROR] Failed to capture webcam image {image_folder}")
            
#             status = resume_printer()
#             if status is False:
#                 print(f"[ERROR] Failed to resume printer after webcam capture.") 


#         Imageindex += 1
#         time.sleep(ENDO_PERIOD)  

# except KeyboardInterrupt:
#     print("\n[INFO] Capture stopped by user.")

# prev_layer = Comms.get_printer_layer()
# webcam_index = 0
# endo_index = 0

# try:
#     while True:
#         # Check status from printer
#         current_layer = Comms.get_printer_layer()

#         if current_layer is not None and (current_layer != prev_layer):
#             capture_webcam(webcam_index)
#             webcam_index += 1
        
        


# except KeyboardInterrupt:
#     print("\n[INFO] Capture stopped by user.")
