"""Cấu hình ngôn ngữ dùng chung

Hoàn thiện Singleton đơn luồng để hai biến nhận cùng instance và giữ ngôn ngữ đã đổi.
Điền các ô TODO B1, B2... sau khi làm thử trên giấy.
"""

class AppConfig:
    _instance = None

    def __new__(cls):
        if ...:  # TODO B1
            ...  # TODO B2
        ...  # TODO B3

    def __init__(self):
        if ...:  # TODO B4
            return
        self.language = "vi"
        ...  # TODO B5

if __name__ == "__main__":
    first = AppConfig()
    first.language = "en"
    second = AppConfig()
    print(first is second)
    print(...)  # TODO B6
