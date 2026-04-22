# product.py
# This file handles everything related to insurance products
# (creating, updating, suspending, and removing them)

from datetime import datetime


class Product:
    # This dictionary stores all products ever created
    _all_products = {}

    def __init__(self, product_id, name, description, premium_amount, coverage_amount, category="General"):
        self.product_id = product_id
        self.name = name
        self.description = description
        self.premium_amount = premium_amount    # How much the customer pays per month
        self.coverage_amount = coverage_amount  # Maximum amount the insurance will pay out
        self.category = category
        self.status = "active"                  # Can be: active, suspended, or removed
        self.created_at = datetime.now()
        self.updated_at = datetime.now()

        # Save this product to the dictionary
        Product._all_products[product_id] = self

    # --- CREATE a new product ---
    @classmethod
    def create(cls, product_id, name, description, premium_amount, coverage_amount, category="General"):
        if product_id in cls._all_products:
            raise ValueError(f"A product with ID '{product_id}' already exists.")
        product = cls(product_id, name, description, premium_amount, coverage_amount, category)
        print(f"[Product] '{name}' has been created. (ID: {product_id})")
        return product

    # --- UPDATE an existing product ---
    def update(self, name=None, description=None, premium_amount=None, coverage_amount=None, category=None):
        if self.status == "removed":
            raise PermissionError("You cannot update a product that has been removed.")
        if name:                        self.name = name
        if description:                 self.description = description
        if premium_amount is not None:  self.premium_amount = premium_amount
        if coverage_amount is not None: self.coverage_amount = coverage_amount
        if category:                    self.category = category
        self.updated_at = datetime.now()
        print(f"[Product] '{self.name}' has been updated.")

    # --- SUSPEND a product (customers cannot subscribe to it anymore) ---
    def suspend(self):
        if self.status == "removed":
            raise PermissionError("You cannot suspend a product that has been removed.")
        self.status = "suspended"
        self.updated_at = datetime.now()
        print(f"[Product] '{self.name}' has been suspended.")

    # --- REACTIVATE a suspended product ---
    def reactivate(self):
        if self.status == "removed":
            raise PermissionError("You cannot reactivate a product that has been removed.")
        self.status = "active"
        self.updated_at = datetime.now()
        print(f"[Product] '{self.name}' is now active again.")

    # --- REMOVE a product permanently ---
    def remove(self):
        self.status = "removed"
        self.updated_at = datetime.now()
        print(f"[Product] '{self.name}' has been permanently removed.")

    # --- Find a product by its ID ---
    @classmethod
    def get_by_id(cls, product_id):
        if product_id not in cls._all_products:
            raise KeyError(f"No product found with ID '{product_id}'.")
        return cls._all_products[product_id]

    # --- Print a list of all products ---
    @classmethod
    def list_all(cls):
        print("\n" + "=" * 55)
        print("  ALL INSURANCE PRODUCTS")
        print("=" * 55)
        for p in cls._all_products.values():
            # Pick a label based on the product's status
            label = {"active": "[ACTIVE]", "suspended": "[SUSPENDED]", "removed": "[REMOVED]"}.get(p.status, "[UNKNOWN]")
            print(f"  {label} [{p.product_id}] {p.name}")
            print(f"      Monthly Premium : ${p.premium_amount:,.2f}")
            print(f"      Coverage        : ${p.coverage_amount:,.2f}")
            print(f"      Category        : {p.category}")
        print("=" * 55 + "\n")

    def __str__(self):
        return f"Product({self.product_id}, {self.name}, ${self.premium_amount}/month, {self.status})"