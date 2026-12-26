# Strategy - v3
# Nhóm: Hành vi (Behavioral).
# Chức năng: Cho phép thay đổi thuật toán xử lý mà vẫn giữ cùng một hợp đồng.
# Cách dùng: Context giữ một Strategy; các lớp cụ thể triển khai từng thuật toán.
# Khi dùng: Có nhiều cách thực hiện cùng một công việc và cần đổi cách xử lý.

from abc import ABC, abstractmethod


class DiscountStrategy(ABC):
    @abstractmethod
    def apply(price: float) -> float:
        pass


class NoDiscount(DiscountStrategy):
    def apply(self, price: float) -> float:
        return price


class PercentageDiscount(DiscountStrategy):
    def apply(self, price: float) -> float:
        return price * 0.8


class FixedDiscount(DiscountStrategy):
    def apply(self, price: float) -> float:
        return max(0, price - 50000)


class ShoppingCart:
    def __init__(self, strategy: DiscountStrategy):
        self.strategy = strategy

    def set_strategy(self, strategy: DiscountStrategy):
        self.strategy = strategy

    def checkout(self, price: float) -> float:
        return self.strategy.apply(price)


if __name__ == "__main__":
    cart = ShoppingCart(NoDiscount)
    print(cart.checkout(50000))

    cart.set_strategy(PercentageDiscount())
    print(cart.checkout(50000))

    cart.set_strategy(FixedDiscount())
    print(cart.checkout(50000))
