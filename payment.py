class Payment:
    def __init__(self, payment_id, policyholder, product, amount, status="paid"):
        self.payment_id = payment_id
        self.policyholder = policyholder
        self.product = product
        self.amount = amount
        self.status = status

    # Process payment
    def process_payment(self, amount):
        if self.policyholder.status != "active":
            print(f"Payment denied: {self.policyholder.name} is suspended.")
            return
        self.amount = amount
        self.status = "paid"

    # Apply penalty if overdue
    def apply_penalty(self, penalty_amount):
        if self.status != "paid":
            self.amount += penalty_amount
            self.status = "penalized"

    # Send reminder
    def send_reminder(self):
        if self.status != "paid":
            print(f"Reminder: {self.policyholder.name} has pending payment for {self.product.product_name}")

    # Display payment
    def display_payment(self):
        print(f"Payment ID: {self.payment_id}")
        print(f"Policyholder: {self.policyholder.name}")
        print(f"Product: {self.product.product_name}")
        print(f"Amount: {self.amount}")
        print(f"Status: {self.status}")
