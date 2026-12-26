# Factory Method - v2
# Nhóm: Khởi tạo (Creational).
# Chức năng: Giao quyết định tạo loại đối tượng cụ thể cho phương thức của lớp con.
# Cách dùng: Định nghĩa Product và Creator chung; mỗi ConcreteCreator tạo Product phù hợp.
# Khi dùng: Quy trình xử lý giống nhau nhưng loại đối tượng cần tạo có thể thay đổi.
from abc import ABC, abstractmethod


class Transport(ABC):
    @abstractmethod
    def deliver(self) -> None:
        pass


class Truck(Transport):
    def deliver(self) -> None:
        print("Delivering goods by truck!")


class Ship(Transport):
    def deliver(self) -> None:
        print("Delivering goods by ship!")


class LogisticFactory(ABC):
    @abstractmethod
    def create_transport(self) -> Transport:
        pass

    def plan_delivery(self) -> None:
        transport = self.create_transport()
        transport.deliver()


class RoadFactory(LogisticFactory):
    def create_transport(self) -> Transport:
        return Truck()


class SeaFactory(LogisticFactory):
    def create_transport(self) -> Transport:
        return Ship()


if __name__ == "__main__":
    factory = RoadFactory()
    RoadFactory.plan_delivery()

    factory = SeaFactory()
    SeaFactory.plan_delivery()
