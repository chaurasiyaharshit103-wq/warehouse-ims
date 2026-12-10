import sys, os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
import pytest
from product import StockItem, BaseProduct

def test_valid_item():
    p = StockItem('SKU-99', 'Router', 4500.0, 10, 'A', '4')
    assert p.location.get_code() == 'Zone-A-Rack4'
    assert p.calculate_tax() == 810.0

def test_negative_qty():
    with pytest.raises(ValueError):
        StockItem('SKU-1', 'Pen', 10.0, -5, 'A', '1')

def test_string_qty():
    with pytest.raises(TypeError):
        StockItem('SKU-1', 'Pen', 10.0, "abc", 'A', '1')

def test_negative_price():
    with pytest.raises(ValueError):
        StockItem('SKU-1', 'Pen', -10.0, 5, 'A', '1')

def test_empty_sku():
    with pytest.raises(ValueError):
        StockItem('', 'Pen', 10.0, 5, 'A', '1')

def test_abstract_class():
    with pytest.raises(TypeError):
        BaseProduct('SKU-1', 'Pen', 10.0)
