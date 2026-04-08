# Policy Management System

## Overview
This project implements a Policy Management System for an insurance company using Python. The system manages policyholders, products, and payments, allowing policy managers to perform key operations efficiently.

## Folder Structure

policy_management_system (folder)
  policyholder.py                        # Defines the Policyholder class
  product.py                             # Defines the Product class
  payment.py                             # Defines the Payment class
  main.py                                # Demonstrates all functionality
  main.py_demonstration_result.png       # Screenshot of program output
  README.md


## Classes and Features

### 1. Policyholder (policyholder.py)

* Attributes: id, name, status
* Methods:
  * register(): Register a new policyholder
  * suspend(): Suspend the policyholder
  * reactivate(): Reactivate the policyholder


### 2. Product (product.py)

* Attributes: product_id, product_name, product_price, product_status
* Methods:
  * update_product(name=None, price=None): Update product name and/or price
  * suspend_product(): Suspend the product
  * reactivate_product(): Reactivate the product
  * display_product(): Show product details


### 3. Payment (payment.py)

* Attributes: payment_id, policyholder, product, amount, status
* Methods:
  * process_payment(amount): Process payment for a product
  * apply_penalty(penalty_amount): Add penalty to overdue payments
  * send_reminder(): Notify policyholder of pending payment
  * display_payment(): Show payment details
  

## How to Run

1. Ensure all files are in the same folder.
2. Open a terminal in the folder.
3. Run the program: `python main.py`

4. The program demonstrates:
   * Policyholder registration, suspension, and reactivation
   * Product creation, update, suspension, and reactivation
   * Payment processing, penalties, and reminders


## Example Output

Below is a screenshot of the program’s output:

![Program Output](main.py_demonstration_result.png)


## Notes

* Python 3.x is required.
* All operations are demonstrated in main.py.
* The system uses Object-Oriented Programming (OOP) principles to structure the policy management system.