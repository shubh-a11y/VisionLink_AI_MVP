import os
import shutil
from pathlib import Path

# Source folders (your downloaded ODIR-5K structure)
source_base = "data/datasets"

# Destination folders (for Azure Custom Vision)
dest_base = "image_data"

# All 8 disease categories from your ODIR-5K dataset
disease_mapping = {
    "ageDegeneration": "AgeDegeneration_Fundus",
    "cataract": "Cataract_Fundus",
    "diabetes": "DR_Fundus",
    "glaucoma": "Glaucoma_Fundus",
    "hypertension": "Hypertension_Fundus",
    "myopia": "Myopia_Fundus",
    "normal": "Normal_Fundus",
    "others": "Others_Fundus"
}

def copy_images(source_folder, dest_folder, count=55):
    """Copy N images from source to destination, clearing destination first"""
    
    # Clear destination folder if it exists
    if os.path.exists(dest_folder):
        shutil.rmtree(dest_folder)
        print(f"🗑️  Cleared existing: {dest_folder}")
    
    # Create fresh destination folder
    os.makedirs(dest_folder, exist_ok=True)
    
    # Get all image files
    source_path = os.path.join(source_base, source_folder)
    
    if not os.path.exists(source_path):
        print(f"❌ Source folder not found: {source_path}")
        return 0
    
    files = [f for f in os.listdir(source_path) 
             if f.lower().endswith(('.jpg', '.jpeg', '.png'))][:count]
    
    # Copy files
    copied = 0
    for file in files:
        src_path = os.path.join(source_path, file)
        dest_path = os.path.join(dest_folder, file)
        
        if os.path.isfile(src_path):
            shutil.copy(src_path, dest_path)
            copied += 1
    
    print(f"✅ Copied {copied} images to {dest_folder}")
    return copied

# Main execution
print("🚀 Starting ODIR-5K data organization...\n")

total_images = 0

for source_folder, dest_name in disease_mapping.items():
    dest_path = os.path.join(dest_base, dest_name)
    count = copy_images(source_folder, dest_path, count=55)
    total_images += count
    print()

print(f"✅ COMPLETE! Total images organized: {total_images}")
print(f"📁 Location: {dest_base}/")
print("\n📊 Your folders:")
for dest_name in disease_mapping.values():
    path = os.path.join(dest_base, dest_name)
    if os.path.exists(path):
        num_files = len(os.listdir(path))
        print(f"   - {dest_name}: {num_files} images")
