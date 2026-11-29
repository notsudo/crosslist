from decimal import Decimal
from pathlib import Path

import pytest

from crosslist.ebay import EBAY_CONDITIONS, format_ebay
from crosslist.models import Listing, Condition

def test_every_condition_has_an_ebay_name():
    for condition in Condition:
        assert condition in EBAY_CONDITIONS

def test_format_ebay_has_the_fields():
    item= Listing(sku="CL001", title='Vintage Nike Windbreaker',brand='Nike',size='L',price=Decimal('45.00'),condition=Condition.VERY_GOOD,description='Teal and Purple', photos=[Path("1.jpg"),Path('2.jpg')],)
    text = format_ebay(item)
    assert "TITLE: Vintage Nike Windbreaker" in text
    assert "PRICE: 45.00" in text
    assert "CONDITION: Pre-owned-Excellent" in text
    assert "BRAND: Nike" in text
    assert "SIZE: L" in text
    assert "PHOTOS: 1.jpg, 2.jpg" in text

def test_format_ebay_rejects_long_title():
    item= Listing(sku="CL001", title='Vintage Nike Windbreaker' + 81,brand='Nike',size='L',price=Decimal('45.00'),condition=Condition.VERY_GOOD,description='Teal and Purple', photos=[Path("1.jpg"),Path('2.jpg')],)
    with pytest.raises(ValueError, match="80"):
        format_ebay(item)
