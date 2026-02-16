"""
Model inference and prediction logic
Handles model loading and defect prediction
"""

import numpy as np
import time
from typing import Dict, Any, Optional
import torch
import base64
from io import BytesIO
from PIL import Image

# Defect classes
DEFECT_CLASSES = [
    "Normal",
    "Center",
    "Donut",
    "Edge-Loc",
    "Edge-Ring",
    "Loc",
    "Near-full",
    "Random",
    "Scratch",
    "none"
]


def load_model(model_path: str = "models/best_model.pth"):
    """
    Load trained PyTorch model
    
    Args:
        model_path: Path to model file
    
    Returns:
        Loaded model or None if not found
    """
    
    try:
        # Try to load model
        model = torch.load(model_path, map_location=torch.device('cpu'))
        model.eval()
        print(f"✅ Model loaded from {model_path}")
        return model
    
    except FileNotFoundError:
        print(f"⚠️  Model file not found at {model_path}")
        print("📝 Using mock predictions for demo")
        return None
    
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        print("📝 Using mock predictions for demo")
        return None


def predict_defect(image_array: np.ndarray, model: Optional[Any] = None) -> Dict[str, Any]:
    """
    Predict defect type from wafer image
    
    Args:
        image_array: Preprocessed image array (1, 1, H, W)
        model: Trained model (if None, use mock predictions)
    
    Returns:
        Dictionary with prediction results
    """
    
    start_time = time.time()
    
    if model is not None:
        # Real model prediction
        try:
            with torch.no_grad():
                # Convert to tensor
                image_tensor = torch.from_numpy(image_array).float()
                
                # Get model prediction
                output = model(image_tensor)
                probabilities = torch.softmax(output, dim=1)
                
                # Get predicted class and confidence
                confidence, predicted_idx = torch.max(probabilities, dim=1)
                predicted_class = DEFECT_CLASSES[predicted_idx.item()]
                confidence_score = confidence.item()
                
                # Get all class probabilities
                all_probabilities = probabilities[0].cpu().numpy()
                class_probabilities = {
                    DEFECT_CLASSES[i]: float(all_probabilities[i])
                    for i in range(len(DEFECT_CLASSES))
                }
                
                # Generate Grad-CAM (placeholder for now)
                gradcam_image = generate_gradcam(image_array, model, predicted_idx.item())
        
        except Exception as e:
            print(f"Error during real prediction: {e}")
            # Fall back to mock prediction
            return generate_mock_prediction(image_array, start_time)
    
    else:
        # Mock prediction (for testing before model is ready)
        return generate_mock_prediction(image_array, start_time)
    
    inference_time = (time.time() - start_time) * 1000  # Convert to milliseconds
    
    return {
        "predicted_class": predicted_class,
        "confidence": round(confidence_score, 4),
        "class_probabilities": class_probabilities,
        "inference_time_ms": round(inference_time, 2),
        "gradcam_image": gradcam_image,
        "is_defective": predicted_class != "Normal",
        "severity": classify_severity(predicted_class, confidence_score)
    }


def generate_mock_prediction(image_array: np.ndarray, start_time: float) -> Dict[str, Any]:
    """
    Generate mock prediction for testing
    
    Args:
        image_array: Input image
        start_time: Start time for inference timing
    
    Returns:
        Mock prediction result
    """
    
    # Simulate realistic prediction based on image statistics
    mean_intensity = np.mean(image_array)
    std_intensity = np.std(image_array)
    
    # Choose predicted class based on image characteristics
    if mean_intensity > 0.8 and std_intensity < 0.1:
        predicted_class = "Normal"
        confidence = 0.92
    elif std_intensity > 0.3:
        predicted_class = "Random"
        confidence = 0.78
    elif mean_intensity < 0.3:
        predicted_class = "Near-full"
        confidence = 0.85
    else:
        # Random selection for variety
        defect_options = ["Center", "Edge-Loc", "Scratch", "Donut", "Loc"]
        predicted_class = np.random.choice(defect_options)
        confidence = np.random.uniform(0.65, 0.92)
    
    # Generate class probabilities
    class_probabilities = {}
    remaining_prob = 1.0 - confidence
    
    for cls in DEFECT_CLASSES:
        if cls == predicted_class:
            class_probabilities[cls] = confidence
        else:
            # Distribute remaining probability
            class_probabilities[cls] = remaining_prob / (len(DEFECT_CLASSES) - 1)
    
    # Generate mock Grad-CAM
    gradcam_image = generate_mock_gradcam(image_array)
    
    inference_time = (time.time() - start_time) * 1000
    
    return {
        "predicted_class": predicted_class,
        "confidence": round(confidence, 4),
        "class_probabilities": {k: round(v, 4) for k, v in class_probabilities.items()},
        "inference_time_ms": round(inference_time, 2),
        "gradcam_image": gradcam_image,
        "is_defective": predicted_class != "Normal",
        "severity": classify_severity(predicted_class, confidence),
        "mode": "mock"  # Indicate this is mock data
    }


def generate_gradcam(image_array: np.ndarray, model: Any, target_class: int) -> str:
    """
    Generate Grad-CAM visualization
    
    Args:
        image_array: Input image
        model: Trained model
        target_class: Target class for Grad-CAM
    
    Returns:
        Base64 encoded Grad-CAM image
    """
    
    # TODO: Implement real Grad-CAM when model is ready
    # For now, return mock Grad-CAM
    return generate_mock_gradcam(image_array)


def generate_mock_gradcam(image_array: np.ndarray) -> str:
    """
    Generate mock Grad-CAM heatmap for testing
    
    Args:
        image_array: Input image (1, 1, H, W)
    
    Returns:
        Base64 encoded heatmap image
    """
    
    # Extract the image (remove batch and channel dimensions)
    img = image_array[0, 0]  # Shape: (H, W)
    
    # Create a simple heatmap based on intensity
    # Areas with lower intensity (defects) will be highlighted
    heatmap = 1.0 - img  # Invert so defects are hot
    
    # Apply some smoothing
    from scipy.ndimage import gaussian_filter
    heatmap = gaussian_filter(heatmap, sigma=2.0)
    
    # Normalize to 0-255
    heatmap = (heatmap - heatmap.min()) / (heatmap.max() - heatmap.min())
    heatmap = (heatmap * 255).astype(np.uint8)
    
    # Convert to RGB with colormap (red = high attention)
    import cv2
    heatmap_colored = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)
    
    # Overlay on original image
    original_rgb = cv2.cvtColor((img * 255).astype(np.uint8), cv2.COLOR_GRAY2RGB)
    overlay = cv2.addWeighted(original_rgb, 0.5, heatmap_colored, 0.5, 0)
    
    # Convert to PIL Image
    overlay_image = Image.fromarray(overlay)
    
    # Convert to base64
    buffered = BytesIO()
    overlay_image.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    
    return f"data:image/png;base64,{img_str}"


def classify_severity(defect_class: str, confidence: float) -> str:
    """
    Classify severity of defect
    
    Args:
        defect_class: Predicted defect class
        confidence: Prediction confidence
    
    Returns:
        Severity level: "None", "Low", "Medium", "High", "Critical"
    """
    
    if defect_class == "Normal":
        return "None"
    
    # High severity defects
    critical_defects = ["Near-full", "Donut"]
    if defect_class in critical_defects:
        return "Critical" if confidence > 0.8 else "High"
    
    # Medium severity defects
    medium_defects = ["Center", "Edge-Ring", "Scratch"]
    if defect_class in medium_defects:
        return "High" if confidence > 0.8 else "Medium"
    
    # Low severity defects
    low_defects = ["Edge-Loc", "Loc", "Random"]
    if defect_class in low_defects:
        return "Medium" if confidence > 0.8 else "Low"
    
    return "Low"


def batch_predict(image_arrays: list, model: Optional[Any] = None) -> list:
    """
    Perform batch prediction on multiple images
    
    Args:
        image_arrays: List of preprocessed images
        model: Trained model
    
    Returns:
        List of prediction results
    """
    
    results = []
    
    for image_array in image_arrays:
        result = predict_defect(image_array, model)
        results.append(result)
    
    return results
