from abc import ABC, abstractmethod

class Notifier(ABC):
    """
    Interface for notification services.
    This interface supports OCP (Open/Closed Principle) and ISP (Interface Segregation Principle)
    by being focused and allowing new notification types via subclassing.
    """
    @abstractmethod
    def send(self, message: str) -> None:
        """Send a notification message."""
        pass
