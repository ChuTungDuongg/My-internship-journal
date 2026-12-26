# Strategy - v2
# Nhóm: Hành vi (Behavioral).
# Chức năng: Cho phép thay đổi thuật toán xử lý mà vẫn giữ cùng một hợp đồng.
# Cách dùng: Context giữ một Strategy; các lớp cụ thể triển khai từng thuật toán.
# Khi dùng: Có nhiều cách thực hiện cùng một công việc và cần đổi cách xử lý.

from abc import ABC, abstractmethod


class ShippingStrategy(ABC):
    @abstractmethod
    def calculate(self, weight: float) -> float:
        pass


class StandardShipping(ShippingStrategy):
    def calculate(self, weight: float) -> float:
        return weight * 10000


class ExpressShipping(ShippingStrategy):
    def calculate(self, weight: float) -> float:
        return weight * 20000


class SameDayShipping(ShippingStrategy):
    def calculate(self, weight: float) -> float:
        return weight * 35000


class Order:
    def __init__(self, strategy: ShippingStrategy):
        self.strategy = strategy

    def set_strategy(self, strategy: ShippingStrategy):
        self.strategy = strategy

    def shipping_fee(self, weight: float) -> float:
        return self.strategy.calculate(weight)


if __name__ == "__main__":
    order = Order(StandardShipping)
    print(order.shipping_fee(5))

    order.set_strategy(ExpressShipping)
    print(order.shipping_fee(5))

    order.set_strategy(SameDayShipping)
    print(order.shipping_fee(5))
