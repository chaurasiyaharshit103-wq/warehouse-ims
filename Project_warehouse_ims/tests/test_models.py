import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pytest
from models import StockItem, Location, BaseProduct

def test_cannot_instantiate_abstract():
    with pytest.raises(TypeError):
        BaseProduct("x", 10)

def test_tax():
    item = StockItem("Pen", 100, 5, Location("A", "1"))
    assert item.calculate_tax() == 18

def test_add_stock():
    item = StockItem("Pen", 100, 5, Location("A", "1"))
    item.add_stock(5)
    assert item.qty == 10

def test_remove_too_much():
    item = StockItem("Pen", 100, 5, Location("A", "1"))
    with pytest.raises(ValueError):
        item.remove_stock(10)