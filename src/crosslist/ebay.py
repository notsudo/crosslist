from crosslist.models import Condition

EBAY_CONDITIONS = {
    Condition.NEW_WITH_TAGS: "New with tags",
    Condition.NEW_WITHOUT_TAGS: "New without tags",
    Condition.VERY_GOOD: "Pre-owned-Excellent",
    Condition.GOOD: "Pre-owned-Good",
    Condition.FAIR: "Pre-owned-Fair",
}
EBAY_TITLE_LIMIT = 80


def format_ebay(listing):
    if len(listing.title) > EBAY_TITLE_LIMIT:
        raise ValueError(f"title is {len(listing.title)} characters, eBay allows {EBAY_TITLE_LIMIT}")

    photo_names = ", ".join([p.name for p in listing.photos])

    return f"""TITLE: {listing.title}
PRICE: {listing.price}
CONDITION: {EBAY_CONDITIONS[listing.condition]}
BRAND: {listing.brand}
SIZE: {listing.size}

DESCRIPTION:
{listing.description}

PHOTOS: {photo_names}"""
