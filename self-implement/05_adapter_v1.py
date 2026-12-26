# Adapter - v1
# Nhóm: Cấu trúc (Structural).
# Chức năng: Chuyển một giao diện có sẵn thành giao diện mà client mong đợi.
# Cách dùng: Adapter bọc đối tượng cũ, chuyển đổi tham số hoặc kết quả rồi ủy quyền.
# Khi dùng: Cần dùng lại thư viện hoặc lớp có giao diện không khớp với hệ thống.
from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def pay(self, amount: float) -> None:
        pass


class OldPaymentGateway:
    def make_payment(self, value: float) -> None:
        print(f"Paid {value} using old gateway")


class PaymentAdapter(Payment):
    def __init__(self, gateway: OldPaymentGateway):
        self.gateway = gateway

    def pay(self, amount: float) -> None:
        self.gateway.make_payment(amount)


if __name__ == "__main__":
    gateway = OldPaymentGateway()
    payment = PaymentAdapter(gateway)
    payment.pay(500000)
