from crosslist.photos import find_photos

def test_finds_images_sorted_and_skips_junk(tmp_path):
    folder = tmp_path / "CL001"
    folder.mkdir()

    for name in ["2.png", "1.JPG", "3.webp", "notes.txt", ".DS_Store"]:
        (folder/name).write_bytes(b"")

    photos = find_photos(tmp_path, "CL001")

    assert [p.name for p in photos] == ['1.JPG','2.png','3.webp']


def test_missing_folder_means_no_photos(tmp_path):
    assert find_photos(tmp_path,"CL001") == []
