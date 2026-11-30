from crosslist.models import Condition

GRAILED_CONDITIONS = {
    Condition.NEW_WITH_TAGS: "New/Never Worn",
    Condition.NEW_WITHOUT_TAGS: "New/Never Worn",
    Condition.VERY_GOOD: "Gently Used",
    Condition.GOOD: "Used",
    Condition.FAIR: "Very Worn",
}
# shortcut: Grailed has a title limit (site says "too long"), number not measured yet; add a check once found
GRAILED_PHOTO_LIMIT = 18
GRAILED_TITLE_LIMIT = 80
GRAILED_DESCRIPTION_LIMIT = 1500



def format_grailed(listing):
    if len(listing.title) > GRAILED_TITLE_LIMIT:
        raise ValueError(f"title is {len(listing.title)} characters, Grailed allows {GRAILED_TITLE_LIMIT}")
    if len(listing.description) > GRAILED_DESCRIPTION_LIMIT:
        raise ValueError(f"description is {len(listing.description)} characters, Grailed allows {GRAILED_DESCRIPTION_LIMIT}")
    if len(listing.photos) > GRAILED_PHOTO_LIMIT:
        raise ValueError(f"has {len(listing.photos)} photos, Grailed allows {GRAILED_PHOTO_LIMIT}")
    photo_names = ", ".join([p.name for p in listing.photos])

    return f"""TITLE: {listing.title}
PRICE: {listing.price}
CONDITION: {GRAILED_CONDITIONS[listing.condition]}
DESIGNER: {listing.brand}
SIZE: {listing.size}

DESCRIPTION:
{listing.description}

PHOTOS: {photo_names}"""
