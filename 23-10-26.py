class PaymentError(Exception):
    pass


class InvalidAmountError(PaymentError):
    pass


class InsufficientBalanceError(PaymentError):
    pass


class InvalidPaymentMethodError(PaymentError):
    pass


class Payment:
    def __init__(self, customer_name, balance, payment_method):
        self.customer_name = customer_name
        self.balance = balance
        self.payment_method = payment_method
        self.amount = 0

    def process_payment(self, amount):
        self.amount = amount

        if self.amount <= 0:
            raise InvalidAmountError("Amount must be greater than zero")

        elif self.amount > self.balance:
            raise InsufficientBalanceError("Insufficient balance")

        elif self.payment_method not in ["UPI", "Credit Card", "Debit Card"]:
            raise InvalidPaymentMethodError("Invalid payment method")

        self.balance -= self.amount
        print("Payment successful!")

    def display_details(self):
        print(f"Customer name: {self.customer_name}")
        print(f"Balance: {self.balance}")
        print(f"Payment method: {self.payment_method}")
        print(f"Amount: {self.amount}")


D1 = Payment("RAHUL", 5000, "UPI")

try:
    D1.process_payment(1500)

except InvalidAmountError as e:
    print("Error:", e)

except InsufficientBalanceError as e:
    print("Error:", e)

except InvalidPaymentMethodError as e:
    print("Error:", e)

finally:
    print("Process is completed")

D1.display_details()