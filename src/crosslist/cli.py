import argparse

from crosslist.reader import read_listings
from pathlib import Path
from crosslist.ebay import format_ebay


def main(argv=None):
    parser = argparse.ArgumentParser(prog="crosslist")
    parser.add_argument("command", choices=["validate","drafts"])
    parser.add_argument("csv_path")
    args = parser.parse_args(argv)
    try:
        listings = read_listings(args.csv_path)
        if args.command == "drafts":
            out_dir = Path(args.csv_path).parent / "drafts" / "ebay"
            out_dir.mkdir(parents=True, exist_ok=True)
            for listing in listings:
                (out_dir / f"{listing.sku}.txt").write_text(format_ebay(listing))

            print(f"{len(listings)} drafts written to {out_dir}")
        else:
            print(f"{len(listings)} listings OK")
        return 0
    except (ValueError, FileNotFoundError) as error:
        print(error)
        return 1
