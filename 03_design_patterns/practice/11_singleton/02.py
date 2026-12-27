"""Nhật ký trong bộ nhớ dùng chung

Hoàn thiện Singleton đơn luồng để hai nơi ghi vào cùng danh sách mà không xóa dữ liệu cũ.
Điền các ô TODO B1, B2... sau khi làm thử trên giấy.
"""

class MemoryLogger:
    _instance = None

    def __new__(cls):
        if ...:  # TODO B1
            ...  # TODO B2
        ...  # TODO B3

    def __init__(self):
        if ...:  # TODO B4
            return
        self.messages: list[str] = []
        ...  # TODO B5

    def log(self, message: str) -> None:
        ...  # TODO B6

if __name__ == "__main__":
    first = MemoryLogger()
    first.log("start")
    second = MemoryLogger()
    second.log("done")
    print(first is second)
    print(", ".join(first.messages))
