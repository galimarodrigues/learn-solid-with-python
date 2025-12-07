from payment.pix import PixPayment
from payment.credit_card import CreditCardPayment
from payment.boleto import BoletoPayment
from notifications.email import EmailNotifier
from processor.payment_processor import PaymentProcessor
from decimal import Decimal

print("\n=== Payment with Pix ===")
processor: PaymentProcessor = PaymentProcessor(PixPayment(), EmailNotifier())
processor.process(Decimal("150"))

print("\n=== Payment with Credit Card ===")
processor = PaymentProcessor(CreditCardPayment("1234 5678 9876 5432"), EmailNotifier())
processor.process(Decimal("250"))

print("\n=== Payment with Boleto ===")
processor = PaymentProcessor(BoletoPayment(), EmailNotifier())
processor.process(Decimal("90"))
