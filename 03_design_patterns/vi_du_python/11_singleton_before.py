"""Hai đối tượng độc lập không tự chia sẻ thay đổi cấu hình."""


class AppSettings:
    def __init__(self):
        self.mode = "study"


if __name__ == "__main__":
    first = AppSettings()
    first.mode = "practice"
    second = AppSettings()
    print(f"Same instance: {first is second}")
    print(f"Mode seen by second: {second.mode}")
