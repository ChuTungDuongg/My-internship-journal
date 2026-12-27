# Observer - v1
# Nhóm: Hành vi (Behavioral).
# Chức năng: Thông báo sự thay đổi hoặc sự kiện cho nhiều đối tượng đã đăng ký.
# Cách dùng: Subject quản lý đăng ký và hủy đăng ký; Observer nhận thông báo để cập nhật.
# Khi dùng: Nhiều thành phần cần phản ứng với cùng một sự kiện mà ít phụ thuộc nhau.
from abc import ABC, abstractmethod


class Observer(ABC):
    @abstractmethod
    def update(self, news: str) -> None:
        pass


class EmailSubscriber(Observer):
    def update(self, news: str) -> None:
        print(f"Email notification: {news}")


class SMSSubscriber(Observer):
    def update(self, news: str) -> None:
        print(f"Email notification: {news}")


class NewsAgency:
    def __init__(self):
        self.observers: list[Observer] = []

    def attach(self, observer: Observer) -> None:
        self.observers.append(observer)

    def detach(self, observer: Observer) -> None:
        self.observers.remove(observer)

    def notify(self, news: str):
        for observer in self.observers:
            observer.update(news)

    def publish(self, news: str) -> None:
        print(f"New article : {news}")
        self.notify(news)


if __name__ == "__main__":
    agency = NewsAgency()
    email = EmailSubscriber()
    sms = SMSSubscriber()

    agency.attach(email)
    agency.attach(sms)

    agency.publish("Python Pattern Designs")
