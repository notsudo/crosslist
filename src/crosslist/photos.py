from pathlib import Path

PHOTO_EXTENSIONS = {'.jpg','.jpeg','.png','.webp'}

def find_photos(photos_dir,sku):
    folder = Path(photos_dir) / sku

    if not folder.is_dir():
        return []

    photos = []

    for file in folder.iterdir():

        if file.suffix.lower() in PHOTO_EXTENSIONS:
            photos.append(file)

    return sorted(photos)
