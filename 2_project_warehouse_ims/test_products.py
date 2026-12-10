import pytest
from products import StockItem, BaseProduct

def test_TC01_registration_location():
    p = StockItem('SKU-99', 'Router', 4500.0, 10, 'A', '4')
    assert p.qty == 10
    assert p.location.get_code() == 'Zone-A-Rack4'

def test_TC02_negative_qty_clamped():
    p = StockItem('SKU-1', 'Pen', 10.0, -5, 'A', '1')
    assert p.qty == 0

def test_TC03_abstract_class():
    with pytest.raises(TypeError):
        BaseProduct('SKU-1', 'Pen', 10.0)