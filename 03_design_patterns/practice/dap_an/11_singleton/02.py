class MemoryLogger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if getattr(self, "_initialized", False):
            return
        self.messages: list[str] = []
        self._initialized = True

    def log(self, message: str) -> None:
        self.messages.append(message)

if __name__ == "__main__":
    first = MemoryLogger()
    first.log("start")
    second = MemoryLogger()
    second.log("done")
    print(first is second)
    print(", ".join(first.messages))
