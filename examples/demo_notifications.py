from notifications.email import EmailNotifier
from notifications.sms import SMSNotifier
from notifications.interfaces import Notifier

email: Notifier = EmailNotifier()
sms: Notifier = SMSNotifier()

email.send("Your report is ready.")
sms.send("Validation code: 123456")
