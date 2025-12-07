from decimal import Decimal

from payment.interfaces import PaymentMethod
from notifications.interfaces import Notifier

class PaymentProcessor:
    """
    Handles payment processing and notification.
    This class follows SRP (Single Responsibility Principle) by only coordinating payment and notification.
    It also applies DIP (Dependency Inversion Principle) by depending on abstractions (PaymentMethod, Notifier),
    and OCP (Open/Closed Principle) as new payment or notification types can be added without modifying this class.
    """
    def __init__(self, payment_method: PaymentMethod, notifier: Notifier) -> None:
        """Initialize with a payment method and a notifier."""
        self.payment_method: PaymentMethod = payment_method
        self.notifier: Notifier = notifier

    def process(self, amount: Decimal) -> None:
        """Process the payment and send a notification."""
        self.payment_method.pay(amount)
        self.notifier.send(f"Payment of ${amount:.2f} completed successfully!")
