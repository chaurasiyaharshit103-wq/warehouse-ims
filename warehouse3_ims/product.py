# File: warehouse_ims/products.py
from abc import ABC, abstractmethod
import os

# NFR01: Sensitive API key environment variable se load hoti hai
API_KEY = os.getenv("WAREHOUSE_API_KEY")


class Location:
    def __init__(self, aisle, shelf):
        if not str(aisle).strip() or not str(shelf).strip():
            raise ValueError("Aisle and shelf cannot be empty")
        self.aisle = aisle
        self.shelf = shelf

    def get_code(self):
        return f'Zone-{self.aisle}-Rack{self.shelf}'


class BaseProduct(ABC):
    def __init__(self, sku, name, price):
        # Missing statements: input validation
        if not isinstance(sku, str) or not sku.strip():
            raise ValueError("SKU must be a non-empty string")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string")
        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError("Price must be a non-negative number")
        self.sku = sku
        self.name = name
        self.price = price

    @abstractmethod
    def calculate_tax(self):
        pass


class StockItem(BaseProduct):
    def __init__(self, sku, name, price, qty, aisle, shelf):
        super().__init__(sku, name, price)
        # Missing statements: quantity validation
        if not isinstance(qty, int) or isinstance(qty, bool):
            raise TypeError("Quantity must be an integer")
        if qty < 0:
            raise ValueError("Quantity cannot be negative")
        self._qty = qty
        self.location = Location(aisle, shelf)

    @property
    def qty(self):
        return self._qty

    def calculate_tax(self):
        return self.price * 0.18


if __name__ == '__main__':
    try:
        p = StockItem('SKU-99', 'Router', 4500.0, 10, 'A', '4')
        print(f'Product: {p.name} | Location: {p.location.get_code()} | Tax: Rs. {p.calculate_tax()}')
    except (ValueError, TypeError) as e:
        print(f"Invalid input: {e}")