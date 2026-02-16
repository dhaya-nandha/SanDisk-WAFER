"""
Image preprocessing utilities
Handles image loading, resizing, normalization
"""

import numpy as np
from PIL import Image
import io
import cv2


def preprocess_image(image_bytes: bytes, target_size=(224, 224)):
    """
    Preprocess uploaded wafer map image
    
    Args:
        image_bytes: Raw image bytes from upload
        target_size: Target size for model input (default: 224x224)
    
    Returns:
        Preprocessed image array ready for model inference
    """
    
    # Convert bytes to PIL Image
    image = Image.open(io.BytesIO(image_bytes))
    
    # Convert to grayscale if not already
    if image.mode != 'L':
        image = image.convert('L')
    
    # Resize to target size
    image = image.resize(target_size, Image.Resampling.LANCZOS)
    
    # Convert to numpy array
    image_array = np.array(image)
    
    # Normalize to [0, 1]
    image_array = image_array.astype(np.float32) / 255.0
    
    # Add channel dimension for PyTorch (1, H, W)
    image_array = np.expand_dims(image_array, axis=0)
    
    # Add batch dimension (1, 1, H, W)
    image_array = np.expand_dims(image_array, axis=0)
    
    return image_array


def validate_wafer_image(image_bytes: bytes):
    """
    Validate that uploaded image is appropriate for wafer defect detection
    
    Args:
        image_bytes: Raw image bytes
    
    Returns:
        (is_valid, error_message)
    """
    
    try:
        image = Image.open(io.BytesIO(image_bytes))
        
        # Check if image can be opened
        if image is None:
            return False, "Could not open image"
        
        # Check minimum size
        if image.size[0] < 20 or image.size[1] < 20:
            return False, "Image too small (minimum 20x20 pixels)"
        
        # Check maximum size (prevent memory issues)
        if image.size[0] > 2000 or image.size[1] > 2000:
            return False, "Image too large (maximum 2000x2000 pixels)"
        
        return True, "Valid"
    
    except Exception as e:
        return False, f"Invalid image: {str(e)}"


def enhance_wafer_image(image_array: np.ndarray):
    """
    Apply enhancement techniques to improve defect visibility
    (Optional preprocessing step)
    
    Args:
        image_array: Input image array
    
    Returns:
        Enhanced image array
    """
    
    # Convert to uint8 for OpenCV operations
    image_uint8 = (image_array * 255).astype(np.uint8)
    
    # Apply CLAHE (Contrast Limited Adaptive Histogram Equalization)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(image_uint8)
    
    # Convert back to float32
    enhanced = enhanced.astype(np.float32) / 255.0
    
    return enhanced


def create_mock_wafer_image(defect_type="random"):
    """
    Generate a mock wafer image for testing (when no real data available)
    
    Args:
        defect_type: Type of defect to simulate
    
    Returns:
        Simulated wafer image as numpy array
    """
    
    size = 224
    image = np.ones((size, size), dtype=np.float32)
    
    if defect_type == "center":
        # Add circular defect in center
        center = size // 2
        y, x = np.ogrid[:size, :size]
        mask = (x - center)**2 + (y - center)**2 <= (size // 6)**2
        image[mask] = 0.2
    
    elif defect_type == "edge":
        # Add defects at edges
        image[:10, :] = 0.3
        image[-10:, :] = 0.3
        image[:, :10] = 0.3
        image[:, -10:] = 0.3
    
    elif defect_type == "scratch":
        # Add diagonal scratch
        for i in range(size):
            image[i, i] = 0.1
            if i + 1 < size:
                image[i, i + 1] = 0.2
    
    elif defect_type == "random":
        # Add random defects
        defect_indices = np.random.choice(size * size, size=size * 5, replace=False)
        image.flat[defect_indices] = np.random.uniform(0.1, 0.4, size=size * 5)
    
    # Add batch and channel dimensions
    image = np.expand_dims(image, axis=0)  # Add channel
    image = np.expand_dims(image, axis=0)  # Add batch
    
    return image
