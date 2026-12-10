import os
from abc import ABC, abstractmethod

# NFR01: API key environment variable se load hogi
API_KEY = os.getenv("WAREHOUSE_API_KEY")


class Location:
    def __init__(self, aisle, shelf):
        self.aisle = aisle
        self.shelf = shelf

    def __str__(self):
        return f"Aisle {self.aisle}, Shelf {self.shelf}"


# FR01: Abstract Base Class
class BaseProduct(ABC):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @abstractmethod
    def calculate_tax(self):
        pass


# FR02: Subclass with encapsulation + composition
class StockItem(BaseProduct):
    def __init__(self, name, price, qty, location):
        super().__init__(name, price)
        self._qty = qty            # encapsulated attribute
        self.location = location   # composition (Location object)

    @property
    def qty(self):
        return self._qty

    def add_stock(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self._qty += amount

    def remove_stock(self, amount):
        if amount > self._qty:
            raise ValueError("Insufficient stock")
        self._qty -= amount

    def calculate_tax(self):
        return self.price * 0.18   # 18% GST