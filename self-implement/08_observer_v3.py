# Observer - v3
# Nhóm: Hành vi (Behavioral).
# Chức năng: Thông báo sự thay đổi hoặc sự kiện cho nhiều đối tượng đã đăng ký.
# Cách dùng: Subject quản lý đăng ký và hủy đăng ký; Observer nhận thông báo để cập nhật.
# Khi dùng: Nhiều thành phần cần phản ứng với cùng một sự kiện mà ít phụ thuộc nhau.
from abc import ABC, abstractmethod


class Observer(ABC):
    @abstractmethod
    def update(self, status: str) -> None:
        pass


class Customer(Observer):
    def update(self, status: str) -> None:
        print(f"Customer notified: Order is {status}")


class WareHouse(Observer):
    def update(self, status: str) -> None:
        if status == "confirmed":
            print("Warehouse: Prepare the goods")

        elif status == "Shipped":
            print("Warehouse: Goods have been shipped")


class Order:
    def __init__(self):
        self.observers: list[Observer] = []
        self.status = "Pending"

    def attach(self, observer: Observer) -> None:
        self.observers.append(observer)

    def detach(self, observer: Observer) -> None:
        self.observers.remove(observer)

    def notify(self) -> None:
        for observer in self.observers:
            observer.update(self.status)

    def set_status(self, status: str) -> None:
        self.status = status
        self.notify()


if __name__ == "__main__":
    order = Order()

    order.attach(Customer())
    order.attach(WareHouse())

    order.set_status("Confirmed")
    order.set_status("Shipped")
