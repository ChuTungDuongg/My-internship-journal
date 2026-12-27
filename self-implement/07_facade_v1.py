# Facade - v1
# Nhóm: Cấu trúc (Structural).
# Chức năng: Cung cấp một điểm truy cập đơn giản cho một hệ thống con phức tạp.
# Cách dùng: Facade phối hợp các thành phần bên trong để thực hiện một tác vụ chung.
# Khi dùng: Client phải gọi nhiều bước hoặc biết quá nhiều chi tiết của hệ thống con.
class CPU:
    def start(self) -> None:
        print("CPU started")

    def stop(self) -> None:
        print("CPU stopped")


class Memory:
    def load(self) -> None:
        print("Memory loaded")

    def clear(self) -> None:
        print("Memory cleared")


class Disk:
    def read(self) -> None:
        print("Disk reading")

    def stop(self) -> None:
        print("Disk stopped")


class ComputerFacade:
    def __init__(self):
        self.cpu = CPU()
        self.memory = Memory()
        self.disk = Disk()

    def start(self) -> None:
        self.cpu.start()
        self.memory.load()
        self.disk.read()

    def shutdown(self) -> None:
        self.disk.stop()
        self.memory.clear()
        self.cpu.stop()


if __name__ == "__main__":
    computer = ComputerFacade()

    computer.start()
    computer.shutdown()
