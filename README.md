# crosslist
![tests](https://github.com/notsudo/crosslist/actions/workflows/tests.yml/badge.svg)

Write your clothing listings once, then get them onto eBay, Depop, Vinted and Grailed without typing them four times.

> **Status: early.** Right now crosslist checks your listings and writes eBay drafts you can paste in. Other sites and posting are on the roadmap below.

## What it does today

- Reads a spreadsheet (CSV) of items, one row per item
- Finds each item's photos in a folder named after its SKU
- Checks everything and tells you exactly what's wrong and on which line:

```
$ crosslist validate examples/listings.csv
3 listings OK

$ crosslist validate my-listings.csv
Line 3: unknown condition 'mint'
```

## Install

Needs Python 3.10 or newer.

```bash
git clone https://github.com/notsudo/crosslist.git
cd crosslist
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Usage

```bash
crosslist validate path/to/listings.csv
```

It exits with `0` when the file is good and `1` when something is wrong, so it also works in scripts.

```bash
crosslist drafts path/to/listings.csv
```

Writes one ready-to-paste eBay draft per item to `drafts/ebay/<sku>.txt`, next to your CSV. Titles over eBay's 80-character limit are reported as errors.

## Your files

Put the CSV and a `photos/` folder side by side:

```
my-listings/
├── listings.csv
└── photos/
    ├── CL001/
    │   ├── 1.jpg      ← first photo is the cover
    │   └── 2.jpg
    └── CL002/
        └── 1.png
```

### listings.csv

| column      | required | example                    |
|-------------|----------|----------------------------|
| sku         | yes      | `CL001` (also the photo folder name) |
| title       | yes      | `Vintage Nike Windbreaker` |
| brand       | yes      | `Nike`                     |
| size        | yes      | `L`, `32x30`, `10.5`       |
| price       | yes      | `45.00`                    |
| condition   | yes      | `new_with_tags`, `new_without_tags`, `very_good`, `good` or `fair` |
| description | no       | `Teal and purple, no stains` |

Wrap any value that has a comma in double quotes. See [`examples/listings.csv`](examples/listings.csv).

### Photos

- `.jpg`, `.jpeg`, `.png` and `.webp`, any letter case
- Used in file-name order, so name them `1.jpg`, `2.jpg`, …
- Anything else in the folder (like `.DS_Store`) is skipped

## Run the tests

```bash
pytest -v
```

## Roadmap

- [x] **v0.1** Read and validate listings and photos (`crosslist validate`)
- [ ] **v0.2** Ready-to-paste drafts for each platform
- [ ] **v0.3** Photo prep: crop and resize for each site
- [ ] **v0.4** Post to eBay through its official API
- [ ] **v0.5** Post to one more site with browser automation, plus a local web page to review listings
- [ ] **v1.0** `pip install crosslist`
