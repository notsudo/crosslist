from crosslist.photos import find_photos, prepare_photo
from PIL import Image
import pytest

def test_finds_images_sorted_and_skips_junk(tmp_path):
    folder = tmp_path / "CL001"
    folder.mkdir()

    for name in ["2.png", "1.JPG", "3.webp", "notes.txt", ".DS_Store"]:
        (folder/name).write_bytes(b"")

    photos = find_photos(tmp_path, "CL001")

    assert [p.name for p in photos] == ['1.JPG','2.png','3.webp']


def test_missing_folder_means_no_photos(tmp_path):
    assert find_photos(tmp_path,"CL001") == []


def test_prepare_photo_shrinks_big_photos(tmp_path):
    src = tmp_path / "big.png"
    dest = tmp_path / "out.jpg"
    Image.new("RGB", (4000, 3000)).save(src)
    prepare_photo(src, dest)
    assert Image.open(dest).size == (1600, 1200)

def test_prepare_photo_rejects_broken_file(tmp_path):
    src = tmp_path / "broken.jpg"
    src.write_bytes(b"")

    with pytest.raises(ValueError, match="broken.jpg"):
        prepare_photo(src, tmp_path / "out.jpg")
