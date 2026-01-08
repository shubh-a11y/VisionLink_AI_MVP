# quick_copy.py - Run in your VisionLink_AI_MVP folder
import os
import shutil
from pathlib import Path

# Source and destination paths
source_diabetes = "data/datasets/diabetes"
source_glaucoma = "data/datasets/glaucoma"
source_normal = "data/datasets/normal"

dest_dr = "image_data/DR_Fundus"
dest_glaucoma = "image_data/Glaucoma_Fundus"
dest_normal = "image_data/Normal_Fundus"

# Function to copy N random files
def copy_images(source, destination, count=55):
    os.makedirs(destination, exist_ok=True)
    files = os.listdir(source)[:count]  # Get first 55 images
    for file in files:
        src_path = os.path.join(source, file)
        dest_path = os.path.join(destination, file)
        if os.path.isfile(src_path):
            shutil.copy(src_path, dest_path)
            print(f"✓ Copied {file}")
    print(f"✓ Total copied to {destination}: {len(os.listdir(destination))}")

# Copy all three categories
copy_images(source_diabetes, dest_dr, 55)
copy_images(source_glaucoma, dest_glaucoma, 55)
copy_images(source_normal, dest_normal, 55)

print("\n✅ All images organized! Ready for Azure Custom Vision.")
