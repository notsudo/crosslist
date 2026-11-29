import csv
from decimal import Decimal, InvalidOperation
from crosslist.models import Listing, Condition
from pathlib import Path
from crosslist.photos import find_photos

REQUIRED_COLUMNS = ("sku","title","brand","size","price","condition")


def read_listings(csv_path):
    listings = []
    with open(csv_path, newline="") as file:
        reader = csv.DictReader(file)
        photos_dir = Path(csv_path).parent / "photos"
        for column in REQUIRED_COLUMNS:
            if column not in reader.fieldnames:
                raise ValueError(f"Missing Column: {column}")
        for line_number,row in enumerate(reader, start=2):
            try:
                condition = Condition(row['condition'])
            except ValueError:
                raise ValueError(f"Line {line_number}: unknown condition '{row['condition']}'")
            try:
                price = Decimal(row['price'])
            except InvalidOperation:
                raise ValueError(f"Line {line_number}: invalid price '{row['price']}'")
            listing = Listing(
                sku=row['sku'],
                title=row['title'],
                brand=row['brand'],
                size=row['size'],
                price=price,
                condition=condition,
                description=row.get('description',''),
                photos=find_photos(photos_dir, row['sku'])
            )
            listings.append(listing)
    return listings
