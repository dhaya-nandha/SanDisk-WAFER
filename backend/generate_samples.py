"""
Generate sample wafer images for testing
Run this to create test images if you don't have real wafer data yet
"""

import numpy as np
from PIL import Image
import os


def generate_wafer_image(defect_type, size=224, filename=None):
    """
    Generate a synthetic wafer map image
    
    Args:
        defect_type: Type of defect to generate
        size: Image size (default 224x224)
        filename: Output filename (optional)
    """
    
    # Create base wafer (circular)
    image = np.ones((size, size), dtype=np.uint8) * 200  # Light gray background
    center = size // 2
    
    # Create circular wafer boundary
    y, x = np.ogrid[:size, :size]
    mask = (x - center)**2 + (y - center)**2 <= (center - 10)**2
    image[~mask] = 0  # Black background outside wafer
    
    # Add defects based on type
    if defect_type == "normal":
        # No defects, just clean wafer
        pass
    
    elif defect_type == "center":
        # Central defect cluster
        center_mask = (x - center)**2 + (y - center)**2 <= (size // 6)**2
        image[center_mask & mask] = 50  # Dark defect
    
    elif defect_type == "edge-loc":
        # Defects at edge
        edge_mask = ((x - center)**2 + (y - center)**2 >= (center - 30)**2) & mask
        image[edge_mask] = 60
    
    elif defect_type == "edge-ring":
        # Ring pattern at edge
        ring_mask = (
            ((x - center)**2 + (y - center)**2 >= (center - 40)**2) &
            ((x - center)**2 + (y - center)**2 <= (center - 20)**2) &
            mask
        )
        image[ring_mask] = 70
    
    elif defect_type == "scratch":
        # Diagonal scratch
        for i in range(size):
            if 0 <= i < size:
                image[i, i] = 40
                if i + 1 < size:
                    image[i, i + 1] = 60
                if i - 1 >= 0:
                    image[i, i - 1] = 60
    
    elif defect_type == "random":
        # Random scattered defects
        num_defects = size * 3
        defect_y = np.random.randint(0, size, num_defects)
        defect_x = np.random.randint(0, size, num_defects)
        
        for dy, dx in zip(defect_y, defect_x):
            if mask[dy, dx]:
                # Create small defect cluster
                for i in range(-2, 3):
                    for j in range(-2, 3):
                        ny, nx = dy + i, dx + j
                        if 0 <= ny < size and 0 <= nx < size and mask[ny, nx]:
                            image[ny, nx] = np.random.randint(40, 80)
    
    elif defect_type == "donut":
        # Donut-shaped defect
        donut_outer = (x - center)**2 + (y - center)**2 <= (size // 3)**2
        donut_inner = (x - center)**2 + (y - center)**2 <= (size // 6)**2
        donut_mask = donut_outer & ~donut_inner & mask
        image[donut_mask] = 50
    
    elif defect_type == "near-full":
        # Almost complete failure
        failure_mask = mask & (np.random.rand(size, size) < 0.85)
        image[failure_mask] = np.random.randint(30, 70, size=(size, size))[failure_mask]
    
    elif defect_type == "loc":
        # Localized cluster
        cluster_center_x = center + size // 4
        cluster_center_y = center - size // 6
        loc_mask = (
            (x - cluster_center_x)**2 + (y - cluster_center_y)**2 <= (size // 8)**2
        ) & mask
        image[loc_mask] = 55
    
    # Convert to PIL Image
    pil_image = Image.fromarray(image, mode='L')
    
    # Save if filename provided
    if filename:
        pil_image.save(filename)
        print(f"✅ Generated: {filename}")
    
    return pil_image


def generate_sample_dataset(output_dir="data/sample_wafers"):
    """Generate a complete set of sample wafer images"""
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    defect_types = [
        "normal",
        "center",
        "edge-loc",
        "edge-ring",
        "scratch",
        "random",
        "donut",
        "near-full",
        "loc"
    ]
    
    print("🔧 Generating sample wafer images...")
    print(f"📁 Output directory: {output_dir}")
    print()
    
    for defect_type in defect_types:
        # Generate 3 samples of each type
        for i in range(1, 4):
            filename = f"{output_dir}/wafer_{defect_type}_{i}.png"
            generate_wafer_image(defect_type, size=224, filename=filename)
    
    print()
    print(f"✅ Generated {len(defect_types) * 3} sample images")
    print(f"📂 Location: {output_dir}/")
    print()
    print("You can now use these images to test your application!")


if __name__ == "__main__":
    generate_sample_dataset()
