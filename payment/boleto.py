from decimal import Decimal
from payment.interfaces import PaymentMethod

class BoletoPayment(PaymentMethod):
    """
    Payment method for boleto transactions.
    This class follows LSP (Liskov Substitution Principle) as it can be used wherever PaymentMethod is expected.
    It also supports OCP by extending PaymentMethod without modifying existing code.
    """
    def pay(self, amount: Decimal) -> None:
        """Process a boleto payment."""
        print(f"[BOLETO] Generating boleto for ${amount:.2f}...")
