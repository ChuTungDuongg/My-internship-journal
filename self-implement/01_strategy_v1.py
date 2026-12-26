# Strategy - v1
# Nhóm: Hành vi (Behavioral).
# Chức năng: Cho phép thay đổi thuật toán xử lý mà vẫn giữ cùng một hợp đồng.
# Cách dùng: Context giữ một Strategy; các lớp cụ thể triển khai từng thuật toán.
# Khi dùng: Có nhiều cách thực hiện cùng một công việc và cần đổi cách xử lý.

from abc import ABC, abstractmethod


class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: float) -> None:
        pass


class CashPayment(PaymentStrategy):
    def pay(self, amount: float) -> None:
        print(f" Paid {amount} by Cash")


class CardPayment(PaymentStrategy):
    def pay(self, amount: float) -> None:
        print(f" Paid {amount} by Card")


class ShoppingCart:
    def __init__(self, strategy: PaymentStrategy):
        self.strategy = strategy

    def set_strategy(self, strategy: PaymentStrategy):
        self.strategy = strategy

    def checkout(self, amount: float):
        self.strategy.pay(amount)


if __name__ == "__main__":
    cart = ShoppingCart(CashPayment())
    cart.checkout(100)

    cart.set_strategy(CardPayment())
    cart.checkout(100)
