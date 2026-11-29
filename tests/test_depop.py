from decimal import Decimal
from pathlib import Path

import pytest

from crosslist.depop import format_depop,DEPOP_CONDITIONS
from crosslist.models import Listing, Condition


def test_every_condition_has_an_depop_name():
    for condition in Condition:
        assert condition in DEPOP_CONDITIONS


def test_format_depop_has_the_fields():
    item= Listing(sku="CL001", title='Vintage Nike Windbreaker',brand='Nike',size='L',price=Decimal('45.00'),condition=Condition.VERY_GOOD,description='Teal and Purple', photos=[Path("1.jpg"),Path('2.jpg')],)
    text = format_depop(item)
    assert "DESCRIPTION:\nVintage Nike Windbreaker" in text
    assert "PRICE: 45.00" in text
    assert "CONDITION: Used - Excellent" in text
    assert "BRAND: Nike" in text
    assert "SIZE: L" in text
    assert "PHOTOS: 1.jpg, 2.jpg" in text


def test_format_depop_rejects_long_description():
    item= Listing(sku="CL001", title='x' * 1000,brand='Nike',size='L',price=Decimal('45.00'),condition=Condition.VERY_GOOD,description='Teal and Purple', photos=[Path("1.jpg"),Path('2.jpg')],)
    with pytest.raises(ValueError, match="1000"):
        format_depop(item)


def test_format_depop_rejects_too_many_photos():
    item = Listing(
        sku="CL001", title="Tee", brand="Nike", size="L",
        price=Decimal("45.00"), condition=Condition.VERY_GOOD,
        photos=[Path("p.jpg")] * 9,
    )
    with pytest.raises(ValueError, match="8"):
        format_depop(item)
