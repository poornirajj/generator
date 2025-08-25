# Mock inventory data (each product is a dict)
inventory = [
    {"id": 1, "name": "Laptop", "stock": 10},
    {"id": 2, "name": "Mouse", "stock": 0},
    {"id": 3, "name": "Keyboard", "stock": 5},
    {"id": 4, "name": "Monitor", "stock": 3},
    {"id": 5, "name": "USB Drive", "stock": 0},
    {"id": 6, "name": "Tablet", "stock": 7},
    {"id": 7, "name": "Camera", "stock": 2},
    {"id": 8, "name": "Printer", "stock": 0},
    {"id": 9, "name": "Scanner", "stock": 1},
    {"id": 10, "name": "Speaker", "stock": 4},
]

# Generator expression to filter in-stock products
in_stock_products = (product for product in inventory if product["stock"] > 0)

# Generator function to lazily yield products with pagination
def lazy_inventory_viewer(products, per_page=5):
    count = 0
    for product in products:
        yield product
        count += 1
        if count % per_page == 0:
            input(f"\n-- Scroll for next {per_page} products -- Press Enter --\n")
    raise StopIteration("End of product list")

# Usage: iterate through generator
viewer = lazy_inventory_viewer(in_stock_products, per_page=5)

try:
    while True:
        product = next(viewer)
        print(f"Product: {product['name']}, Stock: {product['stock']}")
except StopIteration as e:
    print(f"\n{e}")
