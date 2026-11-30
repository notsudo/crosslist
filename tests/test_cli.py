from crosslist.cli import main
from PIL import Image

def test_validate_good_file(tmp_path,capsys):
    csv_file = tmp_path / "listing.csv"
    csv_file.write_text("sku,title,brand,size,price,condition,description\nCL001,Tee,NiKe,S,23,good,red with a shark on it\nCL002,Kmrii Sweater,Kmrii,L,25.32,new_with_tags,japenese kmrii sweater yellow and black")
    code = main(['validate', str(csv_file)])
    assert code == 0
    output = capsys.readouterr().out
    assert "2 listings OK" in output

def test_validate_bad_file(tmp_path,capsys):
    csv_file = tmp_path / "listing.csv"
    csv_file.write_text("sku,title,brand,size,price,condition,description\nCL001,Tee,NiKe,S,23,mint,red with a shark on it")
    code = main(['validate', str(csv_file)])
    assert code == 1
    output = capsys.readouterr().out
    assert "mint" in output

def test_validate_missing_file(tmp_path, capsys):
    code = main(["validate", str(tmp_path / "nope.csv")])
    assert code == 1
    output = capsys.readouterr().out
    assert "nope.csv" in output


def test_drafts_writes_one_file_per_item(tmp_path,capsys):
    csv_file = tmp_path / "Listings.csv"
    csv_file.write_text("sku,title,brand,size,price,condition,description\nCL001,Tee,NiKe,S,23,good,red with a shark on it\nCL002,Kmrii Sweater,Kmrii,L,25.32,new_with_tags,japenese kmrii sweater yellow and black")
    code = main(["drafts",str(csv_file)])
    assert code == 0
    assert( tmp_path / "drafts" / "ebay" / "CL001.txt").exists()
    assert( tmp_path / "drafts" / "ebay" / "CL002.txt").exists()
    assert( tmp_path / "drafts" / "depop" / "CL001.txt").exists()
    assert( tmp_path / "drafts" / "vinted" / "CL001.txt").exists()
    assert( tmp_path / "drafts" / "grailed" / "CL001.txt").exists()

def test_photos_writes_prepared_jpgs(tmp_path,capsys):
    csv_file = tmp_path / "listings.csv"
    csv_file.write_text("sku,title,brand,size,price,condition\n"
                        "CL001,Tee,Nike,L,20,good\n")
    (tmp_path / "photos" / "CL001").mkdir(parents=True)
    Image.new("RGB", (100,100)).save(tmp_path / "photos" / "CL001" / "1.png")

    main(["photos", str(csv_file)])
    assert(tmp_path / "prepared" / "CL001" / "1.jpg").exists()
