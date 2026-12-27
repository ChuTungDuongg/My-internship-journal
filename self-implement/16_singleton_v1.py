# Singleton - v1
# Nhóm: Khởi tạo (Creational).
# Chức năng: Kiểm soát việc cấp một instance dùng chung trong phạm vi đã xác định.
# Cách dùng: Giữ instance ở cấp lớp, trả lại khi gọi lần sau và tránh khởi tạo lại trạng thái.
# Khi dùng: Cần dùng chung một đối tượng và đã xác định rõ trách nhiệm quản lý vòng đời.
class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def log(self, message: str) -> None:
        print(f"LOG: {message}")


if __name__ == "__main__":
    logger1 = Logger()
    logger2 = Logger()

    logger1.log("Application stated!")
    logger2.log("User log in")

    print(logger1 is logger2)
