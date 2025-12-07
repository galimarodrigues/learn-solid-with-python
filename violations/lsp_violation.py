class PaymentMethod:
    def pay(self, amount: float) -> None:
        pass

class Pix(PaymentMethod):
    def pay(self, amount: float) -> None:
        print("Pix OK")

class InvalidPayment(PaymentMethod):
    """
    This class violates LSP (Liskov Substitution Principle) because it does not behave as a proper PaymentMethod.
    It raises an exception instead of processing a payment, breaking substitutability.
    """
    def pay(self, amount: float) -> None:
        raise Exception("I don't know how to pay!")  # violates LSP
