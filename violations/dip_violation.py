from abc import ABC, abstractmethod

class Notifier(ABC):
    """
    Abstract base class for notifiers (correct DIP usage).
    In a DIP-compliant design, PaymentProcessor would depend on this abstraction.
    """
    @abstractmethod
    def send(self, msg: str) -> None:
        pass

class EmailService(Notifier):
    def send(self, msg: str) -> None:
        print("Email:", msg)

class PaymentProcessor:
    """
    This class violates DIP (Dependency Inversion Principle) because it depends directly on a concrete class (EmailService),
    instead of an abstraction. This makes it hard to extend or replace the notification mechanism.
    The correct approach would be to depend on NotifierABC (see above).
    """
    def __init__(self) -> None:
        self.notifier: EmailService = EmailService()  # depends on concrete implementation → violates DIP
    # Correct: self.notifier: NotifierABC
