from policyholder import Policyholder
from product import Product
from payment import Payment

# --- Policyholders ---
ph1 = Policyholder(1, "Catman")
ph2 = Policyholder(2, "Catwoman")

# Suspend/reactivate policyholders
ph1.suspend()
ph2.reactivate()

print(f"{ph1.name} status: {ph1.status}")
print(f"{ph2.name} status: {ph2.status}")

# --- Products ---
prod1 = Product(101, "Health Insurance", 1000)
prod1.display_product()
prod1.update_product(price=1200)
prod1.display_product()
prod1.suspend_product()
prod1.display_product()
prod1.reactivate_product()
prod1.display_product()

# --- Payments ---
pay1 = Payment(201, ph1, prod1, 0)
pay2 = Payment(202, ph2, prod1, 0)

pay1.process_payment(prod1.product_price)
pay2.process_payment(prod1.product_price)

# Apply penalty to one to demonstrate
pay1.apply_penalty(100)

# Send reminders (if any)
pay1.send_reminder()
pay2.send_reminder()  # Should not print anything because paid

# Display payment details
pay1.display_payment()
pay2.display_payment()
