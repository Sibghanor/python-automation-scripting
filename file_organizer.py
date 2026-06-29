import os
import shutil

folder = r"D:\sibgha_noor"

for file in os.listdir(folder):
    file_path = os.path.join(folder, file)

    if file.endswith((".jpeg", ".png", ".jpg")):
        dest = os.path.join(folder, "images")
        os.makedirs(dest, exist_ok=True)
        shutil.move(file_path, os.path.join(dest, file))

    elif file.endswith((".pdf", ".docx")):
        dest = os.path.join(folder, "files")
        os.makedirs(dest, exist_ok=True)
        shutil.move(file_path, os.path.join(dest, file))

print("Files organized")