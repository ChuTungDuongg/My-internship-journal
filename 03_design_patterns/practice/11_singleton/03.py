"""Bộ nhớ đệm kết quả dùng chung

Hoàn thiện Singleton đơn luồng và hàm đọc ghi để nơi thứ hai đọc được kết quả đã lưu.
Điền các ô TODO B1, B2... sau khi làm thử trên giấy.
"""

class ResultCache:
    _instance = None

    def __new__(cls):
        if ...:  # TODO B1
            ...  # TODO B2
        ...  # TODO B3

    def __init__(self):
        if ...:  # TODO B4
            return
        self.values: dict[str, str] = {}
        ...  # TODO B5

    def put(self, key: str, value: str) -> None:
        ...  # TODO B6

    def get(self, key: str) -> str:
        ...  # TODO B7

if __name__ == "__main__":
    first = ResultCache()
    first.put("lesson", "ready")
    second = ResultCache()
    print(first is second)
    print(second.get("lesson"))
    print(second.get("unknown"))
