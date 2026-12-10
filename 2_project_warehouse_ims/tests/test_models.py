import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pytest
from models import StockItem, Location, BaseProduct

def make_item(qty=5):
    return StockItem("SKU1", "Pen", 100, qty, Location("A1-S1"))

def test_abstract_class():
    with pytest.raises(TypeError):
        BaseProduct("SKU1", "x", 10)

def test_negative_qty_rejected():
    with pytest.raises(ValueError):
        make_item(-1)

def test_tax():
    assert make_item().calculate_tax() == 18

def test_valuation():
    assert make_item(5).valuation() == 590

def test_status():
    assert make_item(0).valuation_status() == "Out of Stock"

def test_location():
    assert make_item().location.full_location() == "Aisle A1, Shelf S1"