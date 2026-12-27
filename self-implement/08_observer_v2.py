# Observer - v2
# Nhóm: Hành vi (Behavioral).
# Chức năng: Thông báo sự thay đổi hoặc sự kiện cho nhiều đối tượng đã đăng ký.
# Cách dùng: Subject quản lý đăng ký và hủy đăng ký; Observer nhận thông báo để cập nhật.
# Khi dùng: Nhiều thành phần cần phản ứng với cùng một sự kiện mà ít phụ thuộc nhau.
from abc import ABC, abstractmethod


class Observer(ABC):
    @abstractmethod
    def update(self, price: float) -> None:
        pass


class MobileApp(Observer):
    def update(self, price: float) -> None:
        print(f"Mobile app: Stock Price = {price}")


class TradingBot(Observer):
    def update(self, price: float) -> None:
        if price > 100:
            print("Trading bot: sell signal!")
        else:
            print("Trading bot: hold position!")


class StockMarket:
    def __init__(self):
        self.observers: list[Observer] = []
        self.price = 0.0

    def attach(self, observer: Observer) -> None:
        self.observers.append(observer)

    def detach(self, observer: Observer) -> None:
        self.observers.remove(observer)

    def notify(self) -> None:
        for observer in self.observers:
            observer.update(self.price)

    def set_price(self, price: float) -> None:
        self.price = price
        self.notify()


if __name__ == "__main__":
    market = StockMarket()
    market.attach(MobileApp())
    market.attach(TradingBot())

    market.set_price(100)
    market.set_price(200)
