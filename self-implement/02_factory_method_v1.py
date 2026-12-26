# Factory Method - v1
# Nhóm: Khởi tạo (Creational).
# Chức năng: Giao quyết định tạo loại đối tượng cụ thể cho phương thức của lớp con.
# Cách dùng: Định nghĩa Product và Creator chung; mỗi ConcreteCreator tạo Product phù hợp.
# Khi dùng: Quy trình xử lý giống nhau nhưng loại đối tượng cần tạo có thể thay đổi.

from abc import ABC, abstractmethod


class Notification(ABC):
    @abstractmethod
    def send(self, message: str) -> None:
        pass


class EmailNotification(Notification):
    def send(self, message: str) -> None:
        print(f"Email: {message}")


class SMSNotification(Notification):
    def send(self, message: str) -> None:
        print(f"SMS: {message}")


class NotificationFactory(ABC):
    @abstractmethod
    def create(self) -> Notification:
        pass

    def notify(self, message: str) -> None:
        notification = self.create()
        notification.send(message)


class EmailFactory(NotificationFactory):
    def create(self) -> Notification:
        return EmailNotification()


class SMSFactory(NotificationFactory):
    def create(self) -> Notification:
        return SMSNotification()


if __name__ == "__main__":
    factory = EmailFactory()
    factory.notify("hello world")

    factory = SMSFactory()
    factory.notify("hello world")
