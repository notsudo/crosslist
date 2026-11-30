from pathlib import Path
from PIL import Image, ImageOps

PHOTO_EXTENSIONS = {'.jpg','.jpeg','.png','.webp'}
MAX_PHOTO_SIZE = 1600


def find_photos(photos_dir,sku):
    folder = Path(photos_dir) / sku

    if not folder.is_dir():
        return []

    photos = []

    for file in folder.iterdir():

        if file.suffix.lower() in PHOTO_EXTENSIONS:
            photos.append(file)

    return sorted(photos)

def prepare_photo(src, dest):
    image = Image.open(src)
    image = ImageOps.exif_transpose(image)
    image = image.convert('RGB')
    image.thumbnail((MAX_PHOTO_SIZE, MAX_PHOTO_SIZE))
    image.save(dest,'JPEG', quality=85)
