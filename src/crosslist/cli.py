import argparse
from crosslist.photos import prepare_photo
from crosslist.reader import read_listings
from pathlib import Path
from crosslist.ebay import format_ebay
from crosslist.depop import format_depop
from crosslist.vinted import format_vinted
from crosslist.grailed import format_grailed

FORMATTERS = {
    "ebay": format_ebay,
    "depop": format_depop,
    "vinted": format_vinted,
    "grailed": format_grailed,
}


def main(argv=None):
    parser = argparse.ArgumentParser(prog="crosslist")
    parser.add_argument("command", choices=["validate","drafts","photos"])
    parser.add_argument("csv_path")
    args = parser.parse_args(argv)
    try:
        listings = read_listings(args.csv_path)
        if args.command == "drafts":
            for site, format_draft in FORMATTERS.items():
                out_dir = Path(args.csv_path).parent / "drafts" / site
                out_dir.mkdir(parents=True, exist_ok=True)
                for listing in listings:
                    (out_dir / f"{listing.sku}.txt").write_text(format_draft(listing))
            print(f"{len(listings)} drafts written for {len(FORMATTERS)} sites")
        elif args.command == "photos":
            count = 0
            for listing in listings:
                out_dir = Path(args.csv_path).parent / "prepared" / listing.sku
                out_dir.mkdir(parents=True, exist_ok=True)
                for photo in listing.photos:
                    prepare_photo(photo, out_dir / f"{photo.stem}.jpg")
                    count += 1
            print(f"{count} photos prepared")
        else:
            print(f"{len(listings)} listings OK")
        return 0
    except (ValueError, FileNotFoundError) as error:
        print(error)
        return 1
