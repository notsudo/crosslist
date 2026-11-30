from decimal import Decimal
from pathlib import Path

import pytest

from crosslist.grailed import format_grailed,GRAILED_CONDITIONS
from crosslist.models import Listing, Condition


def test_every_condition_has_an_grailed_name():
    for condition in Condition:
        assert condition in GRAILED_CONDITIONS


def test_format_grailed_has_the_fields():
    item= Listing(sku="CL001", title='Vintage Nike Windbreaker',brand='Nike',size='L',price=Decimal('45.00'),condition=Condition.VERY_GOOD,description='Teal and Purple', photos=[Path("1.jpg"),Path('2.jpg')],)
    text = format_grailed(item)
    assert "TITLE: Vintage Nike Windbreaker" in text
    assert "PRICE: 45.00" in text
    assert "CONDITION: Gently Used" in text
    assert "DESIGNER: Nike" in text
    assert "SIZE: L" in text
    assert "PHOTOS: 1.jpg, 2.jpg" in text


def test_format_grailed_rejects_long_title():
    item= Listing(sku="CL001", title='x' * 81,brand='Nike',size='L',price=Decimal('45.00'),condition=Condition.VERY_GOOD,description='Teal and Purple', photos=[Path("1.jpg"),Path('2.jpg')],)
    with pytest.raises(ValueError, match="80"):
        format_grailed(item)


def test_format_grailed_rejects_long_description():
    item= Listing(sku="CL001", title='x',brand='Nike',size='L',price=Decimal('45.00'),condition=Condition.VERY_GOOD,description='x' * 1501 , photos=[Path("1.jpg"),Path('2.jpg')],)
    with pytest.raises(ValueError, match="1500"):
        format_grailed(item)


def test_format_grailed_rejects_too_many_photos():
    item = Listing(
        sku="CL001", title="Tee", brand="Nike", size="L",
        price=Decimal("45.00"), condition=Condition.VERY_GOOD,
        photos=[Path("p.jpg")] * 19,
    )
    with pytest.raises(ValueError, match="18"):
        format_grailed(item)
