import os
import shutil

# The folder you want to clean ('.' means the current folder)
folder_path = '.' 

# Define your 'Magic' rules
file_types = {
    "Python_Scripts": [".py"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Images": [".jpg", ".png", ".jpeg"],
    "Web_Files": [".html", ".css", ".js"]
}

# The Magic Loop
for filename in os.listdir(folder_path):
    for folder_name, extensions in file_types.items():
        for ext in extensions:
            if filename.endswith(ext):
                # Create the folder if it doesn't exist
                os.makedirs(folder_name, exist_ok=True)
                # Move the file!
                shutil.move(filename, os.path.join(folder_name, filename))
                print(f"✨ Magic: Moved {filename} to {folder_name}")