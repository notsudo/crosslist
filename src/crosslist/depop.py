from crosslist.models import Condition

DEPOP_CONDITIONS = {
    Condition.NEW_WITH_TAGS: "Brand new",
    Condition.NEW_WITHOUT_TAGS: "Like new",
    Condition.VERY_GOOD: "Used - Excellent",
    Condition.GOOD: "Used - Good",
    Condition.FAIR: "Used - Fair",
}

DEPOP_DESCRIPTION_LIMIT = 1000
DEPOP_PHOTO_LIMIT = 8


def format_depop(listing):
    description = f"{listing.title}\n{listing.description}"
    if len(description) > DEPOP_DESCRIPTION_LIMIT:
        raise ValueError(f"description is {len(description)} characters, Depop allows {DEPOP_DESCRIPTION_LIMIT}")
    if len(listing.photos) > DEPOP_PHOTO_LIMIT:
        raise ValueError(f"has {len(listing.photos)} photos, Depop allows {DEPOP_PHOTO_LIMIT}")
    photo_names = ", ".join([p.name for p in listing.photos])

    return f"""DESCRIPTION:
{description}

CONDITION: {DEPOP_CONDITIONS[listing.condition]}
BRAND: {listing.brand}
SIZE: {listing.size}
PRICE: {listing.price}

PHOTOS: {photo_names}"""
