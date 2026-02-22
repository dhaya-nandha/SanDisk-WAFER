import torch
import torch.nn as nn
from torchvision import models
import os

MODEL_PATH = os.path.join("models", "best_model_9class.pth")

def build_model(device):
    model = models.resnet50(weights=None)

    model.fc = nn.Sequential(
        nn.Dropout(0.3),
        nn.Linear(model.fc.in_features, 256),
        nn.ReLU(),
        nn.Dropout(0.2),
        nn.Linear(256, 9)
    )

    checkpoint = torch.load(MODEL_PATH, map_location=device)

    # handle both formats
    if "model_state_dict" in checkpoint:
        model.load_state_dict(checkpoint["model_state_dict"], strict=True)
    else:
        model.load_state_dict(checkpoint, strict=True)

    model.to(device)
    model.eval()

    return model