class AppConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if getattr(self, "_initialized", False):
            return
        self.language = "vi"
        self._initialized = True

if __name__ == "__main__":
    first = AppConfig()
    first.language = "en"
    second = AppConfig()
    print(first is second)
    print(second.language)
