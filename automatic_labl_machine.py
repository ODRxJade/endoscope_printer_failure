###  Automatic Label Machine
# Function: From the folder structure created by capture_frames.py which stores the images of each session,
#           this script will automatically label the images with the correct labels based on the type of training
#           data 
#
# Author: Jaden and Nishal
# Last Modified: 24-1-26 by Nishal
# Version: 1.1

import os
import csv
import shutil

CSV_FILE = 'sessions.csv'
IMAGES_DIR = './images'
TRAINING_DIR = './training_data'
FOOTAGE_INDEX_FILE = os.path.join(IMAGES_DIR, 'footage_index.txt')

# 1. Check if CSV exists
if not os.path.exists(CSV_FILE):
    print(f"[ERROR] {CSV_FILE} does not exist. Please run capture_frames.py first.")
    exit(1)

# 2. Read CSV
with open(CSV_FILE, newline='') as f:
    reader = csv.DictReader(f)
    sessions = list(reader)

# 3. Process each session
for session in sessions:

    # Noting down session details
    session_id = session['session_id']
    try:
        fail_frame = int(session['fail_frame'])
    except ValueError:
        print(f"[WARNING] Invalid fail_frame for session {session_id}, skipping.")
        continue
    try:
        start_frame = int(session['start_frame'])
    except ValueError:
        print(f"[WARNING] Invalid start_frame for session {session_id}, skipping.")
        continue
    fail_type = session['type'].strip()

    session_path = os.path.join(IMAGES_DIR, session_id)
    if not os.path.isdir(session_path):
        print(f"[WARNING] Session folder not found: {session_path}, skipping.")
        continue

    # Ensure target folders exist
    normal_dir = os.path.join(TRAINING_DIR, 'normal')
    type_dir = os.path.join(TRAINING_DIR, fail_type)
    idle_dir = os.path.join(TRAINING_DIR, 'idle')
    camera_blocked_dir = os.path.join(TRAINING_DIR, 'camera_blocked')
    os.makedirs(normal_dir, exist_ok=True)
    os.makedirs(type_dir, exist_ok=True)
    os.makedirs(idle_dir, exist_ok=True)
    os.makedirs(camera_blocked_dir, exist_ok=True)

    # Move files
    for filename in os.listdir(session_path):
        if not filename.lower().endswith('.jpg'):
            continue
        try:
            frame_number = int(filename.split('_')[3].split('.')[0])
        except (IndexError, ValueError):
            print(f"[WARNING] Could not parse frame number from {filename}, skipping.")
            continue

        src = os.path.join(session_path, filename)
        
        if frame_number < start_frame:
            dest = os.path.join(idle_dir, filename)
        elif start_frame <= frame_number < fail_frame:
            dest = os.path.join(normal_dir, filename)
        else:
            dest = os.path.join(type_dir, filename)

        shutil.move(src, dest)

    # Delete processed session folder
    try:
        os.rmdir(session_path)
    except OSError:
        # If still contains non-image files, remove recursively
        shutil.rmtree(session_path, ignore_errors=True)


# 4. Reset sessions.csv after processing
with open(CSV_FILE, 'w') as f:
    f.write("session_id,start_frame,fail_frame,type\n")  # Reset the CSV file

print("[INFO] Processing complete. All sessions organised and footage_index reset.")