import os

# Give folder path
folder_path = r"C:\Users\sachi\Downloads\BS to mail"
# Use function now & extract data from system
Content = os.listdir(folder_path)
# Execute and output
print(f"Content of {folder_path}")
# Use a Loop to print items line-by-line
for item in Content:
    print(item)