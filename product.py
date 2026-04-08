class Product:
    def __init__(self, product_id, product_name, product_price, product_status="active"):
        self.product_id = product_id
        self.product_name = product_name
        self.product_price = product_price
        self.product_status = product_status

    # Update product details
    def update_product(self, name=None, price=None):
        if name:
            self.product_name = name
        if price:
            self.product_price = price

    # Suspend product
    def suspend_product(self):
        self.product_status = "suspended"

    # Reactivate product
    def reactivate_product(self):
        self.product_status = "active"

    # Display product details
    def display_product(self):
        print(f"Product ID: {self.product_id}")
        print(f"Name: {self.product_name}")
        print(f"Price: {self.product_price}")
        print(f"Status: {self.product_status}")
