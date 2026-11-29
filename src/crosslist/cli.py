import argparse

from crosslist.reader import read_listings

def main(argv=None):
    parser = argparse.ArgumentParser(prog="crosslist")
    parser.add_argument("command", choices=["validate"])
    parser.add_argument("csv_path")
    args = parser.parse_args(argv)
    try:
        listings = read_listings(args.csv_path)
        print(f"{len(listings)} listings OK")
        return 0
    except (ValueError, FileNotFoundError) as error:
        print(error)
        return 1
