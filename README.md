# 📦 AI Print Error Detection

> Detecting print failures early can prevent hours of wasted time, conserve material, and protect your 3D printer hardware. This project leverages computer vision and AI to monitor 3D prints in real time and automatically detect common print errors—such as layer shifting, spaghetti failures, or nozzle clogs—before they escalate.

Developed as part of Monash Automations Lab’s research into intelligent manufacturing systems, this system aims to enhance the reliability and sustainability of additive manufacturing workflows.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Build](https://img.shields.io/badge/build-passing-brightgreen)
![Version](https://img.shields.io/badge/version-1.0.0-informational)

---

## 📚 Table of Contents

- [About](#about)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Configuration](#configuration)
- [Screenshots](#screenshots)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

---

## 🧾 About

This project was born out of a practical need within the Monash Automations (MA) Lab: minimizing failed 3D prints that waste time, filament, and machine uptime. While open source print monitoring solutions exist, they often struggle to adapt to specific hardware setups, lighting conditions, and unique failure modes present in different environments.

Our motivation is to create a custom built, highly accurate error detection system tailored specifically to our lab’s 3D printers and operating conditions. By training our own models and designing a system from the ground up, we aim to ensure greater reliability, reduce resource consumption, and help the MA team focus more on innovation and less on troubleshooting failed prints.

This solution is for engineers, researchers, and makers who want smarter, more reliable 3D printing workflows, especially in settings where precision and uptime matter.

---

## ✨ Features

- 🚧 Spaghetti Detection
- 🚧 Printer Control
- 🚧 Webcam sensor
- ❌ Endoscope

---

## ⚙️ Installation

### Requirements

- List any prerequisites (e.g. Python, Node.js, Docker)
- PyTorch
- Python
- Connection to Monash Automations Locl

### Setup

```bash
# Clone the repository
git clone https://github.com/your-username/project-name.git
cd project-name

# Install dependencies
pip install -r requirements.txt  # or npm install

# Get Training Footage
1. Rest footage_index.txt to 0
2. In capture_frames.py, choose the correct IP address to stream from
3. Start capture when the print has started by running capture_frames.py
4. End capture when print has finished
    Note: Must stay connected to the local network to capture the frames
5. Update sessions.csv with:
    Session ID, eg. footage_1
    start_frame, eg 20 (the frame where printer finished warming up and began the first layey)
    fail_frame, eg 20 (the exact frame fail became visible - leave as the last frame number if there is no fail)
    type, eg. normal, extrusion, spaghetti, etc. -- currently, we are only focussing on spaghetti fails.
            This section is CASE + SPELLING SENSITIVE. 

# Sort raw training data
1. Ensure that sessions.csv is properly formatted
2. Run automatic_labl_machine.py
    This script will sort the classes into normal, idle and fail types.
    "Camera_blocked" class must be manually sorted

#Train and use model
1. Google Colab has a training notebook.
    Requires token to access github repo
2. Ensure that model class definition has the correct number of output nodes
3. Train
4. Load checkpoint file and convert to pth file
