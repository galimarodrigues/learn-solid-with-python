from notifications.interfaces import Notifier

class EmailNotifier(Notifier):
    """
    Notifier for sending emails.
    This class follows LSP (Liskov Substitution Principle) and OCP (Open/Closed Principle).
    It can be used wherever Notifier is expected and extends functionality without modifying existing code.
    """
    def send(self, message: str) -> None:
        """Send an email notification."""
        print(f"[EMAIL] Sending email: {message}")
