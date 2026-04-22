# payment.py
# This file handles everything related to payments
# (processing payments, sending reminders, and applying penalties)

from datetime import datetime, timedelta
import uuid


class Payment:
    # A 5% penalty is added to overdue payments
    PENALTY_RATE = 0.05

    # Send a reminder if payment is due within 7 days
    REMINDER_DAYS_BEFORE = 7

    # Dictionary to store all payment records
    _all_payments = {}

    def __init__(self, policyholder_id, product_id, amount, due_date=None):
        # Generate a short unique ID for each payment
        self.payment_id = str(uuid.uuid4())[:8].upper()
        self.policyholder_id = policyholder_id
        self.product_id = product_id
        self.amount = amount
        self.penalty = 0.0
        self.total_due = amount
        # If no due date is given, set it to 30 days from now
        self.due_date = due_date or (datetime.now() + timedelta(days=30))
        self.paid_date = None
        self.status = "pending"   # Can be: pending, paid, overdue, waived
        self.created_at = datetime.now()
        self.notes = []           # Extra notes about this payment

        Payment._all_payments[self.payment_id] = self

    # --- PROCESS a payment (mark it as paid) ---
    def process_payment(self, amount_paid=None):
        if self.status == "paid":
            print(f"[Payment {self.payment_id}] This payment has already been paid.")
            return

        # If no amount is given, assume the full amount is being paid
        paid = amount_paid if amount_paid is not None else self.total_due

        # Check if the customer is paying the full amount
        if paid < self.total_due:
            shortfall = self.total_due - paid
            self.notes.append(f"Partial payment: ${paid:.2f} received. Still owes: ${shortfall:.2f}.")
            print(f"[Payment {self.payment_id}] Partial payment of ${paid:.2f} received. Still owes: ${shortfall:.2f}.")
            return

        # Full payment received - mark as paid
        self.paid_date = datetime.now()
        self.status = "paid"
        self.notes.append(f"Paid ${paid:.2f} on {self.paid_date.strftime('%Y-%m-%d')}.")
        print(f"[Payment {self.payment_id}] [PAID] Payment of ${paid:.2f} received from policyholder {self.policyholder_id}.")

    # --- SEND a payment reminder ---
    def send_reminder(self):
        today = datetime.now()
        days_left = (self.due_date - today).days

        if self.status == "paid":
            print(f"[Payment {self.payment_id}] No reminder needed -- already paid.")
            return

        if days_left <= 0:
            # Payment is overdue - apply penalty
            self._mark_overdue()
            print(f"[OVERDUE] Policyholder {self.policyholder_id} has an overdue payment of "
                  f"${self.total_due:.2f} (was due on {self.due_date.strftime('%Y-%m-%d')}). "
                  f"Penalty added: ${self.penalty:.2f}.")
        elif days_left <= self.REMINDER_DAYS_BEFORE:
            # Payment is coming up soon - send a warning
            print(f"[REMINDER] Policyholder {self.policyholder_id}: Your payment of ${self.total_due:.2f} "
                  f"is due in {days_left} day(s) on {self.due_date.strftime('%Y-%m-%d')}. Please pay on time.")
        else:
            print(f"[Payment {self.payment_id}] No reminder needed -- due in {days_left} day(s).")

    # --- APPLY a late penalty to an overdue payment ---
    def apply_penalty(self):
        if self.status == "paid":
            print(f"[Payment {self.payment_id}] Cannot add a penalty to an already paid invoice.")
            return
        self._mark_overdue()
        print(f"[Payment {self.payment_id}] [PENALTY] A penalty of ${self.penalty:.2f} has been added. New total: ${self.total_due:.2f}.")

    # --- WAIVE (remove) a penalty ---
    def waive_penalty(self):
        if self.penalty == 0:
            print(f"[Payment {self.payment_id}] There is no penalty to remove.")
            return
        self.notes.append(f"Penalty of ${self.penalty:.2f} was waived on {datetime.now().strftime('%Y-%m-%d')}.")
        self.penalty = 0.0
        self.total_due = self.amount
        print(f"[Payment {self.payment_id}] [WAIVED] Penalty removed. Amount reset to ${self.total_due:.2f}.")

    # --- Internal helper: mark payment as overdue and calculate penalty ---
    def _mark_overdue(self):
        if self.status != "overdue":
            self.status = "overdue"
            self.penalty = round(self.amount * self.PENALTY_RATE, 2)
            self.total_due = round(self.amount + self.penalty, 2)

    # --- Find a payment by its ID ---
    @classmethod
    def get_by_id(cls, payment_id):
        if payment_id not in cls._all_payments:
            raise KeyError(f"No payment found with ID '{payment_id}'.")
        return cls._all_payments[payment_id]

    # --- Get all payments for a specific policyholder ---
    @classmethod
    def get_payments_for(cls, policyholder_id):
        return [p for p in cls._all_payments.values() if p.policyholder_id == policyholder_id]

    # --- Print payment details ---
    def display(self):
        labels = {"paid": "[PAID]", "pending": "[PENDING]", "overdue": "[OVERDUE]", "waived": "[WAIVED]"}
        label = labels.get(self.status, "[UNKNOWN]")
        print(f"\n  --- Payment {self.payment_id} ---")
        print(f"    Policyholder : {self.policyholder_id}")
        print(f"    Product      : {self.product_id}")
        print(f"    Amount       : ${self.amount:,.2f}")
        print(f"    Penalty      : ${self.penalty:,.2f}")
        print(f"    Total Due    : ${self.total_due:,.2f}")
        print(f"    Due Date     : {self.due_date.strftime('%Y-%m-%d')}")
        print(f"    Paid Date    : {self.paid_date.strftime('%Y-%m-%d') if self.paid_date else 'Not yet paid'}")
        print(f"    Status       : {label}")
        if self.notes:
            print(f"    Notes        : {' | '.join(self.notes)}")

    def __str__(self):
        return f"Payment({self.payment_id}, holder={self.policyholder_id}, ${self.total_due:.2f}, {self.status})"