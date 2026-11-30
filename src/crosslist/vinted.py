from crosslist.models import Condition

VINTED_CONDITIONS = {
    Condition.NEW_WITH_TAGS: "New with tags",
    Condition.NEW_WITHOUT_TAGS: "New without tags",
    Condition.VERY_GOOD: "Very good",
    Condition.GOOD: "Good",
    Condition.FAIR: "Satisfactory",
}
# shortcut: unconfirmed, sources say title 80-100 and description 2000; raise once tested on the site 
VINTED_TITLE_LIMIT = 80
VINTED_DESCRIPTION_LIMIT = 1500
VINTED_PHOTO_LIMIT = 20


def format_vinted(listing):
    if len(listing.title) > VINTED_TITLE_LIMIT:
        raise ValueError(f"title is {len(listing.title)} characters, Vinted allows {VINTED_TITLE_LIMIT}")
    if len(listing.description) > VINTED_DESCRIPTION_LIMIT:
        raise ValueError(f"description is {len(listing.description)} characters, Vinted allows {VINTED_DESCRIPTION_LIMIT}")
    if len(listing.photos) > VINTED_PHOTO_LIMIT:
        raise ValueError(f"has {len(listing.photos)} photos, Vinted allows {VINTED_PHOTO_LIMIT}")
    photo_names = ", ".join([p.name for p in listing.photos])

    return f"""TITLE: {listing.title}
PRICE: {listing.price}
CONDITION: {VINTED_CONDITIONS[listing.condition]}
BRAND: {listing.brand}
SIZE: {listing.size}

DESCRIPTION:
{listing.description}

PHOTOS: {photo_names}"""
