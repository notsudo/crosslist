from decimal import Decimal
from pathlib import Path

import pytest

from crosslist.vinted import VINTED_CONDITIONS,format_vinted
from crosslist.models import Listing, Condition

def test_every_condition_has_an_vinted_name():
    for condition in Condition:
        assert condition in VINTED_CONDITIONS

def test_format_vinted_has_the_fields():
    item= Listing(sku="CL001", title='Vintage Nike Windbreaker',brand='Nike',size='L',price=Decimal('45.00'),condition=Condition.VERY_GOOD,description='Teal and Purple', photos=[Path("1.jpg"),Path('2.jpg')],)
    text = format_vinted(item)
    assert "TITLE: Vintage Nike Windbreaker" in text
    assert "PRICE: 45.00" in text
    assert "CONDITION: Very good" in text
    assert "BRAND: Nike" in text
    assert "SIZE: L" in text
    assert "PHOTOS: 1.jpg, 2.jpg" in text

def test_format_vinted_rejects_long_title():
    item= Listing(sku="CL001", title='x' * 81,brand='Nike',size='L',price=Decimal('45.00'),condition=Condition.VERY_GOOD,description='Teal and Purple', photos=[Path("1.jpg"),Path('2.jpg')],)
    with pytest.raises(ValueError, match="80"):
        format_vinted(item)

def test_format_vinted_rejects_long_description():
    item= Listing(sku="CL001", title='x',brand='Nike',size='L',price=Decimal('45.00'),condition=Condition.VERY_GOOD,description='x' * 1501 , photos=[Path("1.jpg"),Path('2.jpg')],)
    with pytest.raises(ValueError, match="1500"):
        format_vinted(item)

def test_format_vinted_rejects_too_many_photos():
    item = Listing(
        sku="CL001", title="Tee", brand="Nike", size="L",
        price=Decimal("45.00"), condition=Condition.VERY_GOOD,
        photos=[Path("p.jpg")] * 21,
    )
    with pytest.raises(ValueError, match="20"):
        format_vinted(item)
