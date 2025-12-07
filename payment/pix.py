from decimal import Decimal
from payment.interfaces import PaymentMethod

class PixPayment(PaymentMethod):
    """
    Payment method for Pix transactions.
    This class follows LSP (Liskov Substitution Principle) and OCP (Open/Closed Principle).
    It can be used wherever PaymentMethod is expected and extends functionality without modifying existing code.
    """
    def pay(self, amount: Decimal) -> None:
        """Process a Pix payment."""
        print(f"[PIX] Paying ${amount:.2f} via Pix key...")
