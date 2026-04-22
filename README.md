# Insurance Policy Management System

## What This Project Does
This is a Python program that simulates an insurance company's
policy management system. It allows you to manage policyholders
(customers), insurance products, and payments.

---

## Project Files
The project is made up of 4 files:

- product.py       -- Handles insurance products
- payment.py       -- Handles payments
- policyholder.py  -- Handles policyholders (customers)
- main.py          -- Runs the full demo

---

## Requirements
- Python 3.7 or higher
- No extra libraries needed (uses Python's built-in tools only)

To check if Python is installed, open your terminal and type:
    python --version

If you see something like "Python 3.x.x" you are good to go.
If not, download Python from: https://www.python.org/downloads

---

## How to Run

Step 1 -- Download or unzip the project folder

Step 2 -- Open your terminal (Command Prompt on Windows,
          Terminal on Mac/Linux)

Step 3 -- Navigate to the project folder. For example:
    cd insurance_system

Step 4 -- Run the program:
    python main.py

Note: On some computers you may need to type python3 instead:
    python3 main.py

---

## What the Demo Shows

When you run main.py, it will go through 10 steps:

  Step 1  -- Creates 4 insurance products
             (Health, Life, Auto, Home)

  Step 2  -- Updates and suspends the Auto product

  Step 3  -- Registers 3 policyholders
             (Alice, Bob, and Carol)

  Step 4  -- Subscribes policyholders to products
             Also shows what happens when someone tries
             to subscribe to a suspended product

  Step 5  -- Processes payments for Alice and Bob

  Step 6  -- Demonstrates payment reminders, overdue
             notices, penalties, and penalty waivers

  Step 7  -- Suspends Carol's account and shows that
             suspended accounts cannot make payments,
             then reactivates Carol's account

  Step 8  -- Reactivates the suspended Auto product

  Step 9  -- Displays full account details for Alice and Bob

  Step 10 -- Prints a final summary of all policyholders
             and products

---

## Classes and What They Do

### Product (product.py)
Represents an insurance product (e.g. HealthGuard Basic).

  Methods:
  - Product.create()           -- Create a new product
  - product.update()           -- Update product details
  - product.suspend()          -- Suspend a product
  - product.reactivate()       -- Reactivate a product
  - product.remove()           -- Permanently remove a product
  - Product.list_all()         -- Print all products

### Payment (payment.py)
Represents a payment made by a policyholder.

  Methods:
  - payment.process_payment()  -- Mark a payment as paid
  - payment.send_reminder()    -- Send a reminder or overdue notice
  - payment.apply_penalty()    -- Add a 5% late penalty
  - payment.waive_penalty()    -- Remove the penalty
  - payment.display()          -- Print payment details

### Policyholder (policyholder.py)
Represents a customer (policyholder).

  Methods:
  - Policyholder.register()             -- Register a new customer
  - policyholder.suspend()              -- Suspend an account
  - policyholder.reactivate()           -- Reactivate an account
  - policyholder.deactivate()           -- Permanently close an account
  - policyholder.subscribe_to_product() -- Subscribe to a product
  - policyholder.unsubscribe_from_product() -- Remove a subscription
  - policyholder.make_payment()         -- Make a premium payment
  - policyholder.display_account()      -- Print full account details
  - Policyholder.list_all()             -- Print all policyholders

---

## Status Labels Used in Output

  [ACTIVE]     -- Account or product is active
  [SUSPENDED]  -- Temporarily disabled
  [INACTIVE]   -- Permanently closed
  [REMOVED]    -- Product permanently removed
  [PAID]       -- Payment was successful
  [PENDING]    -- Payment not yet made
  [OVERDUE]    -- Payment is past its due date
  [WAIVED]     -- Penalty was removed by a manager
  [REMINDER]   -- A payment reminder notice
  [ERROR]      -- Something was blocked or went wrong
  [DONE]       -- Program finished successfully

---

## Example Output (shortened)

  --- 1. CREATING INSURANCE PRODUCTS ---
  [Product] 'HealthGuard Basic' has been created. (ID: PRD001)
  [Product] 'LifeShield Premium' has been created. (ID: PRD002)

  --- 9. FULL ACCOUNT DETAILS -- ALICE AND BOB ---
  ============================================================
    ACCOUNT DETAILS -- ALICE JOHNSON
  ============================================================
    ID            : PH001
    Name          : Alice Johnson
    Email         : alice.johnson@email.com
    Status        : [ACTIVE]
    TOTAL PAID    : $320.00
  ============================================================

---

## Author
Avoseh Elizabeth