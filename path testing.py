import os

dog_dir = r'C:\Users\Nour\Desktop\python\M-L\Dogs_vs_cats\dataset\train'

if os.path.exists(dog_dir):
    print("Directory exists.")
else:
    print(f"Directory not found: {dog_dir}")
