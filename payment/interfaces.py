from abc import ABC, abstractmethod
from decimal import Decimal


class PaymentMethod(ABC):
    """
    Interface for payment methods.
    This interface supports OCP (Open/Closed Principle) by allowing new payment methods via subclassing.
    It also supports ISP (Interface Segregation Principle) by being focused and minimal.
    """

    @abstractmethod
    def pay(self, amount: Decimal) -> None:
        """Process a payment of the given amount."""
        pass
