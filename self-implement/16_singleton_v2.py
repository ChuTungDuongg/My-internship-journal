# Singleton - v2
# Nhóm: Khởi tạo (Creational).
# Chức năng: Kiểm soát việc cấp một instance dùng chung trong phạm vi đã xác định.
# Cách dùng: Giữ instance ở cấp lớp, trả lại khi gọi lần sau và tránh khởi tạo lại trạng thái.
# Khi dùng: Cần dùng chung một đối tượng và đã xác định rõ trách nhiệm quản lý vòng đời.
class ConfigManager:
    _instance = None
    settings: dict[str, str]

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super.__new__(cls)
            cls._instance.settings = {}
        return cls._instance

    def set(self, keys: str, value: str) -> None:
        self.settings[keys] = value

    def get(self, keys: str) -> str:
        return self.settings[keys]


if __name__ == "__main__":
    config1 = ConfigManager()
    config1.set("environment", "production")

    config2 = ConfigManager()

    print(config2.get("environment"))
    print(config1 is config2)
