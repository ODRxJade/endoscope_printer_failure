import requests
import os
import time

# === Setup ===
os.makedirs("images", exist_ok=True)
index_file = "images/image_index.txt"

# 1. Read or initialize image index
if os.path.exists(index_file):
    with open(index_file, "r") as f:
        image_index = int(f.read().strip()) + 1
else:
    image_index = 1

# === Continuous capture loop ===
try:
    while True:
        # 2. Capture image
        response = requests.get("http://jaden:8080/?action=snapshot")

        # 3. Save image if response is okay
        if response.status_code == 200:
            filename = f"image_{image_index}.jpg"
            filepath = os.path.join("images", filename)

            with open(filepath, "wb") as f:
                f.write(response.content)

            # Update the index file
            with open(index_file, "w") as f:
                f.write(str(image_index))

            print(f"[INFO] Saved: {filename}")
        else:
            print(f"[ERROR] Failed to capture image {image_index}")

        # 4. Increment and wait
        image_index += 1
        time.sleep(1)  # Capture every 1 second

except KeyboardInterrupt:
    print("\n[INFO] Capture stopped by user.")
