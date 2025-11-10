import os
import cv2

def is_image_valid(img_path):
    """Check if an image file can be read and resized."""
    try:
        img = cv2.imread(img_path)
        if img is None:
            return False  # Cannot read the image
        # Attempt to resize to check validity
        img = cv2.resize(img, (1, 1))
        return True
    except Exception as e:
        print(f"Error reading image {img_path}: {e}")
        return False

def clean_directory(directory):
    """Remove corrupt or unreadable image files."""            
    for img_name in os.listdir(directory):
        img_path = os.path.join(directory, img_name)
        if not is_image_valid(img_path):
            print(f"Deleting unreadable or corrupt file: {img_path}")
            os.remove(img_path)

# Paths to the directories
dog_dir = r'C:\Users\Nour\Desktop\python\M-L\Dogs_vs_cats\dataset\train\Dog'
cat_dir = r'C:\Users\Nour\Desktop\python\M-L\Dogs_vs_cats\dataset\train\Cat'

clean_directory(dog_dir)
clean_directory(cat_dir)
