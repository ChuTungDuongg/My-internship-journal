# Factory Method - v3
# Nhóm: Khởi tạo (Creational).
# Chức năng: Giao quyết định tạo loại đối tượng cụ thể cho phương thức của lớp con.
# Cách dùng: Định nghĩa Product và Creator chung; mỗi ConcreteCreator tạo Product phù hợp.
# Khi dùng: Quy trình xử lý giống nhau nhưng loại đối tượng cần tạo có thể thay đổi.
from abc import ABC, abstractmethod


class Document(ABC):
    @abstractmethod
    def save(self) -> None:
        pass


class WordDocument(Document):
    def save(self) -> None:
        print("Saving word Document!")


class PDFDocument(Document):
    def save(self) -> None:
        print("Saving PDF Document!")


class DocumentFactory(ABC):
    @abstractmethod
    def create_document(self) -> Document:
        pass

    def generate_document(self) -> None:
        document = self.create_document()
        document.save()


class WordFactory(DocumentFactory):
    def create_document(self):
        return WordDocument()


class PDFFactory(DocumentFactory):
    def create_document(self):
        return PDFDocument()


if __name__ == "__main__":
    factory = WordFactory()
    factory.generate_document()

    factory = PDFDocument()
    factory.generate_document()
