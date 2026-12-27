class ResultCache:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if getattr(self, "_initialized", False):
            return
        self.values: dict[str, str] = {}
        self._initialized = True

    def put(self, key: str, value: str) -> None:
        self.values[key] = value

    def get(self, key: str) -> str:
        return self.values.get(key, "missing")

if __name__ == "__main__":
    first = ResultCache()
    first.put("lesson", "ready")
    second = ResultCache()
    print(first is second)
    print(second.get("lesson"))
    print(second.get("unknown"))
