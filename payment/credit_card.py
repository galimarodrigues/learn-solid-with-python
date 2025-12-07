from decimal import Decimal
from payment.interfaces import PaymentMethod

class CreditCardPayment(PaymentMethod):
    """
    Payment method for credit card transactions.
    This class follows LSP (Liskov Substitution Principle) and OCP (Open/Closed Principle).
    It can be used wherever PaymentMethod is expected and extends functionality without modifying existing code.
    """
    def __init__(self, card_number: str) -> None:
        self.card_number: str = card_number

    def pay(self, amount: Decimal) -> None:
        """Process a credit card payment."""
        print(f"[CREDIT CARD] Charging ${amount:.2f} to card {self.card_number[-4:]}...")
