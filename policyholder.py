# policyholder.py
# This file handles everything related to policyholders (customers)
# (registering, suspending, reactivating, subscribing to products, and making payments)

from datetime import datetime
from payment import Payment
from product import Product


class Policyholder:
    # Dictionary to store all registered policyholders
    _all_policyholders = {}

    def __init__(self, holder_id, first_name, last_name, email, phone, date_of_birth):
        self.holder_id = holder_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.phone = phone
        self.date_of_birth = date_of_birth
        self.status = "active"            # Can be: active, suspended, or inactive
        self.registered_at = datetime.now()
        self.subscribed_products = {}     # Stores { product_id: date_subscribed }
        self.payment_history = []         # List of Payment objects for this holder

        Policyholder._all_policyholders[holder_id] = self

    # --- REGISTER a new policyholder ---
    @classmethod
    def register(cls, holder_id, first_name, last_name, email, phone, date_of_birth):
        if holder_id in cls._all_policyholders:
            raise ValueError(f"A policyholder with ID '{holder_id}' already exists.")
        ph = cls(holder_id, first_name, last_name, email, phone, date_of_birth)
        print(f"[Policyholder] [REGISTERED] '{first_name} {last_name}' has been registered. (ID: {holder_id})")
        return ph

    # --- SUSPEND a policyholder account ---
    def suspend(self, reason="No reason provided"):
        if self.status == "suspended":
            print(f"[Policyholder] {self.full_name} is already suspended.")
            return
        self.status = "suspended"
        print(f"[Policyholder] [SUSPENDED] {self.full_name} has been suspended. Reason: {reason}")

    # --- REACTIVATE a suspended account ---
    def reactivate(self):
        if self.status == "active":
            print(f"[Policyholder] {self.full_name} is already active.")
            return
        self.status = "active"
        print(f"[Policyholder] [REACTIVATED] {self.full_name}'s account has been reactivated.")

    # --- DEACTIVATE (close) an account permanently ---
    def deactivate(self):
        self.status = "inactive"
        print(f"[Policyholder] [DEACTIVATED] {self.full_name}'s account has been deactivated.")

    # --- SUBSCRIBE a policyholder to a product ---
    def subscribe_to_product(self, product_id):
        self._require_active()  # Make sure the account is active first
        product = Product.get_by_id(product_id)

        if product.status != "active":
            raise ValueError(f"Cannot subscribe to '{product.name}' because it is currently {product.status}.")

        if product_id in self.subscribed_products:
            print(f"[Policyholder] {self.full_name} is already subscribed to '{product.name}'.")
            return

        self.subscribed_products[product_id] = datetime.now()
        print(f"[Policyholder] {self.full_name} has subscribed to '{product.name}'.")

    # --- UNSUBSCRIBE from a product ---
    def unsubscribe_from_product(self, product_id):
        if product_id not in self.subscribed_products:
            print(f"[Policyholder] {self.full_name} is not subscribed to product '{product_id}'.")
            return
        product = Product.get_by_id(product_id)
        del self.subscribed_products[product_id]
        print(f"[Policyholder] {self.full_name} has unsubscribed from '{product.name}'.")

    # --- MAKE a payment for a subscribed product ---
    def make_payment(self, product_id, amount=None, due_date=None):
        self._require_active()  # Only active accounts can make payments

        if product_id not in self.subscribed_products:
            raise ValueError(f"{self.full_name} is not subscribed to product '{product_id}'.")

        product = Product.get_by_id(product_id)

        # If no amount is given, use the product's monthly premium
        pay_amount = amount if amount is not None else product.premium_amount

        # Create a payment record
        payment = Payment(self.holder_id, product_id, pay_amount, due_date)
        self.payment_history.append(payment)

        # Process the payment immediately
        payment.process_payment()
        return payment

    # --- Get all unpaid payments ---
    def get_pending_payments(self):
        return [p for p in self.payment_history if p.status in ("pending", "overdue")]

    # --- Calculate total amount paid successfully ---
    def get_total_paid(self):
        return sum(p.amount for p in self.payment_history if p.status == "paid")

    # --- Print full account details ---
    def display_account(self):
        labels = {"active": "[ACTIVE]", "suspended": "[SUSPENDED]", "inactive": "[INACTIVE]"}
        label = labels.get(self.status, "[UNKNOWN]")

        print("\n" + "=" * 60)
        print(f"  ACCOUNT DETAILS -- {self.full_name.upper()}")
        print("=" * 60)
        print(f"  ID            : {self.holder_id}")
        print(f"  Name          : {self.full_name}")
        print(f"  Email         : {self.email}")
        print(f"  Phone         : {self.phone}")
        print(f"  Date of Birth : {self.date_of_birth}")
        print(f"  Status        : {label}")
        print(f"  Registered    : {self.registered_at.strftime('%Y-%m-%d %H:%M')}")

        # Show subscribed products
        print(f"\n  SUBSCRIBED PRODUCTS ({len(self.subscribed_products)}):")
        if self.subscribed_products:
            for pid, sub_date in self.subscribed_products.items():
                try:
                    prod = Product.get_by_id(pid)
                    print(f"    - [{pid}] {prod.name} -- ${prod.premium_amount:,.2f}/month (since {sub_date.strftime('%Y-%m-%d')})")
                except KeyError:
                    print(f"    - [{pid}] (product no longer available)")
        else:
            print("    Not subscribed to any products.")

        # Show payment history
        print(f"\n  PAYMENT HISTORY ({len(self.payment_history)} record(s)):")
        if self.payment_history:
            for payment in self.payment_history:
                payment.display()
        else:
            print("    No payments on record.")

        print(f"\n  TOTAL PAID    : ${self.get_total_paid():,.2f}")
        print("=" * 60 + "\n")

    # --- Find a policyholder by their ID ---
    @classmethod
    def get_by_id(cls, holder_id):
        if holder_id not in cls._all_policyholders:
            raise KeyError(f"No policyholder found with ID '{holder_id}'.")
        return cls._all_policyholders[holder_id]

    # --- Print all policyholders ---
    @classmethod
    def list_all(cls):
        print("\n" + "=" * 55)
        print("  ALL POLICYHOLDERS")
        print("=" * 55)
        for ph in cls._all_policyholders.values():
            label = {"active": "[ACTIVE]", "suspended": "[SUSPENDED]", "inactive": "[INACTIVE]"}.get(ph.status, "[UNKNOWN]")
            print(f"  {label} [{ph.holder_id}] {ph.full_name} | {ph.email}")
        print("=" * 55 + "\n")

    # --- Internal helper: block actions if account is not active ---
    def _require_active(self):
        if self.status != "active":
            raise PermissionError(f"This action is not allowed -- {self.full_name}'s account is {self.status.upper()}.")

    # --- Helper property to get the full name easily ---
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return f"Policyholder({self.holder_id}, {self.full_name}, {self.status})"