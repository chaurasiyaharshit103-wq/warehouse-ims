from models import StockItem, Location

loc = Location("A1", "S3")
item = StockItem("Laptop", 50000, 10, loc)

print(item.name, item.qty, item.location)
print("Tax:", item.calculate_tax())
item.add_stock(5)
print("New qty:", item.qty)