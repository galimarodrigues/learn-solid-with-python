class NotificationService:
    """
    This class violates ISP (Interface Segregation Principle) because it forces implementations to define methods
    they may not need (send_email, send_sms, send_push). Each notification type should have its own interface.
    """
    def send_email(self) -> None: pass
    def send_sms(self) -> None: pass
    def send_push(self) -> None: pass

# Implementations are forced to implement methods they don't use → violates ISP
