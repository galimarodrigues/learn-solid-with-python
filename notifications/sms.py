from notifications.interfaces import Notifier

class SMSNotifier(Notifier):
    """Notifier for sending SMS messages."""
    def send(self, message: str) -> None:
        """Send an SMS notification."""
        print(f"[SMS] Sending SMS: {message}")
