"""
inference.py
Production inference module for WM-811K 9-Class Model
"""

import torch
import numpy as np
import cv2
from torchvision import transforms
from model import build_model

# ============================
# CONFIG
# ============================

IMAGE_SIZE = 224

CLASS_NAMES = [
    "Center","Donut","Edge-Loc","Edge-Ring",
    "Loc","Near-full","Random","Scratch","none"
]

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# ============================
# LOAD MODEL
# ============================

model = build_model(device)

# ============================
# PREPROCESS FUNCTION
# ============================

normalize = transforms.Normalize(
    mean=[0.485,0.456,0.406],
    std=[0.229,0.224,0.225]
)

def preprocess_wafer(wafer_map):
    wafer = np.array(wafer_map)

    min_val = wafer.min()
    max_val = wafer.max()

    if max_val > min_val:
        wafer = ((wafer - min_val)/(max_val-min_val)*255).astype(np.uint8)
    else:
        wafer = np.zeros_like(wafer, dtype=np.uint8)

    wafer = cv2.resize(wafer, (IMAGE_SIZE, IMAGE_SIZE))
    # Convert to RGB only if grayscale
    if len(wafer.shape) == 2:
        wafer = cv2.cvtColor(wafer, cv2.COLOR_GRAY2RGB)
    elif wafer.shape[2] == 4:
        wafer = cv2.cvtColor(wafer, cv2.COLOR_RGBA2RGB)
    wafer = wafer.astype(np.float32) / 255.0

    wafer = torch.tensor(wafer).permute(2,0,1)
    wafer = normalize(wafer)

    return wafer.unsqueeze(0).to(device)

# ============================
# PREDICTION FUNCTION
# ============================

def predict_wafer(wafer_map):

    input_tensor = preprocess_wafer(wafer_map)

    with torch.no_grad():
        outputs = model(input_tensor)
        probabilities = torch.softmax(outputs, dim=1)

        confidence, predicted = torch.max(probabilities, 1)

    predicted_class = CLASS_NAMES[predicted.item()]
    confidence_score = round(confidence.item() * 100, 2)

    prob_dict = {
        CLASS_NAMES[i]: round(probabilities[0][i].item() * 100, 2)
        for i in range(len(CLASS_NAMES))
    }

    return {
        "predicted_label": predicted_class,
        "confidence": confidence_score,
        "probabilities": prob_dict
    }