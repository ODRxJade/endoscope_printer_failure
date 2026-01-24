### Capture Frames
# Function: To take images from the raspberry pi camera webserver named jaden.local 
#            and save them in a folder structure that increments with each session.
#
# Author: Jaden and Nishal
# Last Modified: 24-1-26 by Nishal
# Version: 1.1

import requests
import os
import time

# === Setup ===
os.makedirs("images/", exist_ok=True)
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
os.makedirs(f"images/footage_{image_folder}", exist_ok=True)

Imageindex = 0 # Initialize count frames

# === Continuous capture loop ===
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
        time.sleep(120)  # Capture every 2 mins

except KeyboardInterrupt:
    print("\n[INFO] Capture stopped by user.")
