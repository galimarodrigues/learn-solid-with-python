# A class that does too much (validates, pays, and sends receipt) — violates SRP
from decimal import Decimal


class PaymentService:
    """
    A service that validates, processes, and sends receipt (SRP violation).
    This class violates SRP (Single Responsibility Principle) because it handles multiple responsibilities:
    validation, payment processing, and notification. Each responsibility should be in a separate class.
    """
    def process(self, amount: Decimal) -> None:
        print("Validating payment...")
        print("Processing payment...")
        print("Sending receipt by email...")
