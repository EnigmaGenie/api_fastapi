import os
from pathlib import Path
from fastapi import UploadFile
import uuid

UPLOAD_DIR = Path("uploads/")

def delete_article_photo(photo: str):
    if not photo:
        return
    filename = Path(photo).name
    file_path = UPLOAD_DIR / filename

    try:
        if file_path.exists():
            os.remove(file_path)
    except Exception as e:
        print(f"Erreur de suppression photo")

def save_article_photo(file: UploadFile):
    ext = Path(file.filename).suffix
    random_id= uuid.uuid4()
    filename = f"{random_id}{ext}"
    file_path = UPLOAD_DIR / filename

    with open(file_path, "wb") as f:
        f.write(file.file.read())
    
    return f"/uploads/{filename}"