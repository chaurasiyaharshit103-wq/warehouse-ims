import os
from abc import ABC, abstractmethod

API_KEY = os.getenv("WAREHOUSE_API_KEY")


class Location:
    def __init__(self, code):
        self.code = code            # e.g. "A1-S3"

    def full_location(self):
        aisle, shelf = self.code.split("-")
        return f"Aisle {aisle}, Shelf {shelf}"


class BaseProduct(ABC):
    def __init__(self, sku, name, price):
        self.sku = sku              # str
        self.name = name            # str
        self.price = price          # float

    @abstractmethod
    def calculate_tax(self):
        pass


class StockItem(BaseProduct):
    def __init__(self, sku, name, price, qty, location):
        super().__init__(sku, name, price)
        if qty < 0:
            raise ValueError("Stock cannot be negative")   # invariant
        self._qty = qty             # int, encapsulated
        self.location = location    # Location object (composition)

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
        return self.price * 0.18

    def valuation(self):
        return self._qty * (self.price + self.calculate_tax())

    def valuation_status(self):
        return "In Stock" if self._qty > 0 else "Out of Stock"

    def __str__(self):
        return (f"SKU: {self.sku} | {self.name} | Qty: {self._qty} | "
                f"Location: {self.location.full_location()} | "
                f"Value: {self.valuation():.2f} | {self.valuation_status()}")