class StockItem:
    def __init__(self, item_id, name, qty, price):
        self.item_id = item_id
        self.name = name
        self._qty = max(0, qty)
        self.price = max(0.0, price)

    @property
    def total_val(self):
        return self._qty * self.price

item = StockItem('SKU-101', 'Test', -10, 100)
print("Total Value:", item.total_val)
print("Qty clamped to:", item._qty)