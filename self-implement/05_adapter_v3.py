# Adapter - v3
# Nhóm: Cấu trúc (Structural).
# Chức năng: Chuyển một giao diện có sẵn thành giao diện mà client mong đợi.
# Cách dùng: Adapter bọc đối tượng cũ, chuyển đổi tham số hoặc kết quả rồi ủy quyền.
# Khi dùng: Cần dùng lại thư viện hoặc lớp có giao diện không khớp với hệ thống.
from abc import ABC, abstractmethod


class Database(ABC):
    @abstractmethod
    def save(self, data: str) -> None:
        pass

    @abstractmethod
    def load(self) -> str:
        pass


class LegacyDatabase:
    def __init__(self):
        self.record = ""

    def write_record(self, record: str) -> None:
        self.record = record

    def read_record(self) -> str:
        return self.record


class DatabaseAdapter(Database):
    def __init__(self, database: LegacyDatabase):
        self.database = database

    def save(self, data: str) -> None:
        self.database.write_record(data)

    def load(self) -> str:
        return self.database.read_record()


if __name__ == "__main__":
    legacy_db = LegacyDatabase()
    db = DatabaseAdapter(legacy_db)

    db.save("Hello momo!")
    print(db.load())
