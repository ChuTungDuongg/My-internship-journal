# Adapter - v2
# Nhóm: Cấu trúc (Structural).
# Chức năng: Chuyển một giao diện có sẵn thành giao diện mà client mong đợi.
# Cách dùng: Adapter bọc đối tượng cũ, chuyển đổi tham số hoặc kết quả rồi ủy quyền.
# Khi dùng: Cần dùng lại thư viện hoặc lớp có giao diện không khớp với hệ thống.
from abc import ABC, abstractmethod


class WeatherService(ABC):
    @abstractmethod
    def get_temperature(self) -> float:
        pass


class ForeiginWeatherAPI:
    def fetch_weather_data(self) -> dict:
        return {"temp_celsius": 32}


class WeatherAdapter(WeatherService):
    def __init__(self, api: ForeiginWeatherAPI):
        self.api = api

    def get_temperature(self) -> float:
        data = self.api.fetch_weather_data()
        return data["temp_celsius"]


if __name__ == "__main__":
    api = ForeiginWeatherAPI()
    weather = WeatherAdapter(api)
    print(weather.get_temperature())
