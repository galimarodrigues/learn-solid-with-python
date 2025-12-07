from decimal import Decimal


class PaymentProcessor:
    """
    This class violates OCP (Open/Closed Principle) because it must be modified to add new payment types.
    Each new payment method requires editing this class, instead of extending via new subclasses.
    """
    def process(self, type: str, amount: Decimal) -> None:
        if type == "pix":
            print("Paying with Pix")
        elif type == "card":
            print("Paying with Credit Card")
        elif type == "boleto":
            print("Paying with Boleto")
        # For each new method, you MUST edit this class → violates OCP
