### Model Definitions
# Function: Common files with definition of models, feature extraction, and other necessary functions
#
# Author: Nishal
# Last Modified:19-12-25 by Nishal
# Version: 1.0

### Pytorch Dependencies
import pytorch_lightning as pl
import torch.nn as nn
from torchmetrics import Accuracy
from torchvision import transforms
import numpy as np
from torch.utils.data import Dataset
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import models
import torch

### Image Dependencies
from PIL import Image

import requests
import os
import time
import io

#functions
data_transforms = transforms.Compose([
    transforms.Resize(256),
    transforms.Grayscale(),
    transforms.ToTensor(),
    transforms.Normalize(0.299*0.468+ 0.587*0.393+ 0.114*0.390, np.sqrt((0.299*0.468)**2+ (0.587*0.393)**2+ (0.114*0.390)**2))
])

# Constants
NUM_CLASSES = 2
MODEL = "C:\\Users\\nisha\\Desktop\\Monash\\Monash Automations\\Endoscope AI Camera\\endoscope_printer_failure\\models\\version_0\\version_0_model.pth"
classes = ['normal', 'stringing']

model = models.resnet18(weights=None)
model.conv1 = torch.nn.Conv2d(
    1, 64, kernel_size=7, stride=2, padding=3, bias=False
)
model.fc = torch.nn.Linear(model.fc.in_features, NUM_CLASSES)

model.load_state_dict(torch.load(MODEL, map_location="cpu"))
model.eval()


try:
    while True:
        # 2. Capture image
        #response = requests.get("http://jaden:8080/?action=snapshot")  #Endopscope IP Address
        response = requests.get("http://172.24.200.81:8080/?action=snapshot")  # Webcam IP Address

        # 3. Save image if response is okay
        if response.status_code == 200:
            input = Image.open(io.BytesIO(response.content)).convert('RGB')

            input = data_transforms(input).unsqueeze(0)

            with torch.no_grad():
                logits = model(input)
                probs = torch.softmax(logits, dim=1)
                pred_class = torch.argmax(probs, dim=1).item()
                confidence = probs.max().item()
            
            print("Predicted class:", classes[pred_class], "Confidence:", confidence)

        else:
            print(f"[ERROR] Failed to capture image")

        time.sleep(1)  # Capture every 1 second

except KeyboardInterrupt:
    print("\n[INFO] Capture stopped by user.")