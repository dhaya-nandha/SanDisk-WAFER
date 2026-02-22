import torch
import torch.nn as nn
import numpy as np
import pandas as pd
from torchvision import models, transforms
from torch.utils.data import Dataset, DataLoader
import cv2
import random

# ============================
# CONFIG
# ============================

MODEL_PATH = "best_model_9class.pth"
IMAGE_SIZE = 224
NUM_CLASSES = 9

CLASS_NAMES = [
    "Center","Donut","Edge-Loc","Edge-Ring",
    "Loc","Near-full","Random","Scratch","none"
]

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# ============================
# LOAD DATA
# ============================

df = pd.read_pickle("df_labeled.pkl")
test_idx = np.load("test_idx.npy")

# ============================
# DATASET
# ============================

class WaferDataset(Dataset):
    def __init__(self, df, indices):
        self.df = df.iloc[indices].reset_index(drop=True)
        self.transform = transforms.Normalize(
            mean=[0.485,0.456,0.406],
            std=[0.229,0.224,0.225]
        )

    def preprocess(self, wafer_map):
        wafer = np.array(wafer_map)

        min_val = wafer.min()
        max_val = wafer.max()

        if max_val > min_val:
            wafer = ((wafer - min_val)/(max_val-min_val)*255).astype(np.uint8)
        else:
            wafer = np.zeros_like(wafer, dtype=np.uint8)

        wafer = cv2.resize(wafer,(IMAGE_SIZE,IMAGE_SIZE))
        wafer = cv2.cvtColor(wafer, cv2.COLOR_GRAY2RGB)
        wafer = wafer.astype(np.float32)/255.0

        wafer = torch.tensor(wafer).permute(2,0,1)
        wafer = self.transform(wafer)
        return wafer

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx):
        row = self.df.iloc[idx]
        image = self.preprocess(row["waferMap"])
        label = int(row["label_encoded"])
        return image, label

# ============================
# LOAD MODEL
# ============================

model = models.resnet50(weights=None)

model.fc = nn.Sequential(
    nn.Dropout(0.3),
    nn.Linear(model.fc.in_features,256),
    nn.ReLU(),
    nn.Dropout(0.2),
    nn.Linear(256, NUM_CLASSES)
)

checkpoint = torch.load(MODEL_PATH, map_location=device)
model.load_state_dict(checkpoint["model_state_dict"])
model = model.to(device)
model.eval()

# ============================
# GENERATE 10 RANDOM SAMPLES
# ============================

dataset = WaferDataset(df, test_idx)

# Get one sample from each class
selected_indices = []

for class_id in range(9):
    for idx in range(len(dataset)):
        _, label = dataset[idx]
        if label == class_id:
            selected_indices.append(idx)
            break

print("\n🔎 10 Sample Predictions\n")

with torch.no_grad():
    for i, idx in enumerate(selected_indices, 1):
        image, true_label = dataset[idx]

        image = image.unsqueeze(0).to(device)

        outputs = model(image)
        probabilities = torch.softmax(outputs, dim=1)
        confidence, predicted = torch.max(probabilities, 1)

        predicted_class = CLASS_NAMES[predicted.item()]
        true_class = CLASS_NAMES[true_label]
        confidence_score = confidence.item() * 100

        print(f"Sample {i}:")
        print(f"   True Label      : {true_class}")
        print(f"   Predicted Label : {predicted_class}")
        print(f"   Confidence      : {confidence_score:.2f}%")
        print("-" * 40)