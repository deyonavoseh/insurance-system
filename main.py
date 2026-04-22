# main.py
# This is the main file that runs the demo
# It shows all the features of the insurance system working together
# Run this file with: python main.py

from product import Product
from policyholder import Policyholder
from payment import Payment
from datetime import datetime, timedelta


# Helper function to print a nice section header
def section(title):
    print("\n" + "-" * 3 + f"  {title.upper()}  " + "-" * 3)


def main():
    print("\n" + "=" * 65)
    print("   INSURANCE POLICY MANAGEMENT SYSTEM -- DEMO")
    print("=" * 65)

    # -------------------------------------------------------
    # STEP 1: Create insurance products
    # -------------------------------------------------------
    section("1. Creating Insurance Products")

    health = Product.create("PRD001", "HealthGuard Basic",
                            "Essential health coverage for individuals.",
                            premium_amount=120.00, coverage_amount=50_000.00,
                            category="Health")

    life = Product.create("PRD002", "LifeShield Premium",
                          "Comprehensive life insurance with family payout.",
                          premium_amount=200.00, coverage_amount=500_000.00,
                          category="Life")

    auto = Product.create("PRD003", "AutoProtect Plus",
                          "Full vehicle insurance including third-party.",
                          premium_amount=85.00, coverage_amount=30_000.00,
                          category="Auto")

    home = Product.create("PRD004", "HomeSecure Plan",
                          "Home and property protection against disasters.",
                          premium_amount=150.00, coverage_amount=200_000.00,
                          category="Property")

    Product.list_all()

    # -------------------------------------------------------
    # STEP 2: Update and suspend a product
    # -------------------------------------------------------
    section("2. Product Management (Update and Suspend)")

    # Update the auto product's name and price
    auto.update(name="AutoProtect Elite", premium_amount=95.00,
                description="Full vehicle insurance with roadside assistance.")

    # Suspend the auto product so no one can subscribe to it
    auto.suspend()

    Product.list_all()

    # -------------------------------------------------------
    # STEP 3: Register policyholders (customers)
    # -------------------------------------------------------
    section("3. Registering Policyholders")

    alice = Policyholder.register(
        holder_id="PH001",
        first_name="Alice",
        last_name="Johnson",
        email="alice.johnson@email.com",
        phone="+234-801-234-5678",
        date_of_birth="1990-03-15"
    )

    bob = Policyholder.register(
        holder_id="PH002",
        first_name="Bob",
        last_name="Williams",
        email="bob.williams@email.com",
        phone="+234-802-345-6789",
        date_of_birth="1985-07-22"
    )

    # A third policyholder we will use to test suspension
    carol = Policyholder.register(
        holder_id="PH003",
        first_name="Carol",
        last_name="Smith",
        email="carol.smith@email.com",
        phone="+234-803-456-7890",
        date_of_birth="1995-11-08"
    )

    Policyholder.list_all()

    # -------------------------------------------------------
    # STEP 4: Subscribe policyholders to products
    # -------------------------------------------------------
    section("4. Subscribing Policyholders to Products")

    alice.subscribe_to_product("PRD001")    # Alice subscribes to Health
    alice.subscribe_to_product("PRD002")    # Alice subscribes to Life

    bob.subscribe_to_product("PRD001")      # Bob subscribes to Health
    bob.subscribe_to_product("PRD004")      # Bob subscribes to Home

    carol.subscribe_to_product("PRD002")    # Carol subscribes to Life

    # Test: what happens when someone tries to subscribe to a suspended product?
    print("\n[Test] Trying to subscribe Alice to the suspended AutoProtect product:")
    try:
        alice.subscribe_to_product("PRD003")
    except ValueError as e:
        print(f"  [ERROR] {e}")

    # -------------------------------------------------------
    # STEP 5: Process payments for Alice and Bob
    # -------------------------------------------------------
    section("5. Processing Payments")

    alice.make_payment("PRD001")    # Alice pays for HealthGuard
    alice.make_payment("PRD002")    # Alice pays for LifeShield

    bob.make_payment("PRD001")      # Bob pays for HealthGuard
    bob.make_payment("PRD004")      # Bob pays for HomeSecure

    # -------------------------------------------------------
    # STEP 6: Test reminders and penalties
    # -------------------------------------------------------
    section("6. Payment Reminders and Penalties")

    # Create a payment for Carol that is already 10 days overdue
    past_due = datetime.now() - timedelta(days=10)
    overdue_payment = Payment("PH003", "PRD002", amount=200.00, due_date=past_due)
    carol.payment_history.append(overdue_payment)

    # This should trigger an overdue notice and penalty
    overdue_payment.send_reminder()

    # A manager decides to remove Carol's penalty
    overdue_payment.waive_penalty()

    # Create an upcoming payment for Alice due in 3 days
    soon_due = datetime.now() + timedelta(days=3)
    upcoming_payment = Payment("PH001", "PRD001", amount=120.00, due_date=soon_due)
    alice.payment_history.append(upcoming_payment)

    # This should send an upcoming payment reminder
    upcoming_payment.send_reminder()

    # -------------------------------------------------------
    # STEP 7: Suspend and reactivate a policyholder
    # -------------------------------------------------------
    section("7. Suspend and Reactivate Policyholder")

    carol.suspend(reason="Missed three consecutive payments.")

    # Test: suspended customers should not be able to make payments
    print("\n[Test] Carol tries to make a payment while suspended:")
    try:
        carol.make_payment("PRD002")
    except PermissionError as e:
        print(f"  [ERROR] {e}")

    # Reactivate Carol's account
    carol.reactivate()

    # -------------------------------------------------------
    # STEP 8: Reactivate the suspended product
    # -------------------------------------------------------
    section("8. Reactivate Suspended Product")

    auto.reactivate()
    Product.list_all()

    # -------------------------------------------------------
    # STEP 9: Display full account details for Alice and Bob
    # -------------------------------------------------------
    section("9. Full Account Details -- Alice and Bob")

    alice.display_account()
    bob.display_account()

    # -------------------------------------------------------
    # STEP 10: Final summary of the whole system
    # -------------------------------------------------------
    section("10. Final System Summary")

    Policyholder.list_all()
    Product.list_all()

    print("\n[DONE] Demo completed successfully.\n")


# This makes sure main() only runs when you execute this file directly
if __name__ == "__main__":
    main()