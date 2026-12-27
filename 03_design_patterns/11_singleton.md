# Singleton

## 1. Nhóm và định nghĩa

Singleton thuộc nhóm khởi tạo (Creational). Mẫu này kiểm soát việc tạo đối tượng để những nơi cần dùng cùng một đối tượng nhận lại cùng một instance.

Trong ví dụ, hai biến cùng trỏ đến một đối tượng cấu hình. Điều cần kiểm tra là `first is second`, vì hai đối tượng có giá trị bằng nhau vẫn có thể là hai instance khác nhau.

## 2. Ví dụ đời thực

Một ứng dụng học tập có màn hình đọc tài liệu và màn hình làm bài. Cả hai cần đọc cùng chế độ hoạt động. Nếu mỗi màn hình tự tạo cấu hình riêng, thay đổi ở màn hình này sẽ không tự xuất hiện ở màn hình còn lại.

Yêu cầu dùng chung cấu hình có thể giải quyết bằng cách tạo một đối tượng tại điểm khởi động rồi truyền vào hai màn hình. Singleton là một lựa chọn khi cần kiểm soát cả việc cấp instance thông qua lớp. Cần xác định nhu cầu trước khi chọn cách triển khai.

## 3. Vấn đề cần giải quyết

Phân biệt hai câu hỏi: chương trình có cần dùng chung một đối tượng hay không, và có cần chính lớp đó ngăn việc tạo thêm đối tượng hay không. Chỉ tạo một instance trong `main` chưa làm lớp trở thành Singleton.

## 4. Mã trước khi áp dụng

```python
class AppSettings:
    def __init__(self):
        self.mode = "study"

first = AppSettings()
first.mode = "practice"
second = AppSettings()
print(f"Same instance: {first is second}")
print(f"Mode seen by second: {second.mode}")
```

Mã này tạo hai cấu hình độc lập nên `second.mode` vẫn là `study`. Đây chỉ là vấn đề khi nghiệp vụ yêu cầu hai nơi cùng nhìn thấy một cấu hình. [Mã trước chạy được](vi_du_python/11_singleton_before.py).

## 5. Mã sau khi áp dụng

```python
class AppSettings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if getattr(self, "_initialized", False):
            return
        self.mode = "study"
        self._initialized = True

first = AppSettings()
first.mode = "practice"
second = AppSettings()
print(f"Same instance: {first is second}")
print(f"Mode seen by second: {second.mode}")
```

[Mã đầy đủ và unit test](vi_du_python/11_singleton.py). Chạy từ root repo bằng `python 03_design_patterns/vi_du_python/11_singleton.py`. Đây là mẫu học cho một lớp cụ thể trong chương trình đơn luồng.

## 6. Vai trò class và method

`AppSettings` vừa chứa dữ liệu cấu hình vừa kiểm soát việc cấp instance. Thuộc tính lớp `_instance` giữ tham chiếu đến đối tượng dùng chung.

`__new__` quyết định đối tượng nào được trả về khi gọi lớp. `__init__` khởi tạo trạng thái của đối tượng đó. Khi `__new__` trả lại instance cùng lớp, `__init__` vẫn có thể chạy lại, vì vậy cờ `_initialized` ngăn việc ghi đè cấu hình đã thay đổi.

## 7. Trace thực thi

Lần gọi đầu thấy `_instance` là `None` nên `super().__new__(cls)` tạo đối tượng. `__init__` đặt chế độ `study` và đánh dấu đã khởi tạo. Client đổi chế độ thành `practice`.

Lần gọi sau trả lại instance cũ và giữ chế độ `practice` nhờ cờ `_initialized`.

## 8. Output thực tế

```text
Same instance: True
Mode seen by second: practice
```

## 9. UML Class Diagram

```mermaid
classDiagram
    direction LR
    class Client {
        +read_mode()
    }
    class AppSettings {
        <<Singleton>>
        -AppSettings _instance$
        -bool _initialized
        +str mode
        +__new__(cls) AppSettings
        +__init__()
    }
    Client --> AppSettings : requests shared instance
    AppSettings --> AppSettings : stores one reference
```

[Hình UML đã render](hinh_minh_hoa/11_singleton_1.png). Mũi tên từ Client thể hiện việc dùng cấu hình. Vòng tham chiếu ở `AppSettings` thể hiện lớp giữ lại instance của chính mình. Thuộc tính `_instance` thuộc về lớp, còn `mode` thuộc về đối tượng.

## 10. ASCII chép tay

```text
Client A ----> AppSettings <---- Client B
                    |
                    +-- _instance: same shared object

AppSettings() -> __new__ -> create once / reuse
              -> __init__ -> initialize once / keep state
```

## 11. Bảo trì và mở rộng

Khi thêm một thuộc tính cấu hình, cần xác định giá trị mặc định và thời điểm khởi tạo. Nếu thêm tham số vào constructor, phải quy định lần gọi sau có được thay đổi cấu hình hay không. Ví dụ hiện tại không nhận tham số để tránh che khuất câu hỏi đó.

## 12. Liên hệ SOLID

Singleton không tự bảo đảm SOLID. Một lớp vừa giữ nghiệp vụ vừa kiểm soát vòng đời có thể gộp nhiều trách nhiệm. Nếu mọi client gọi trực tiếp một Singleton cụ thể, phụ thuộc sẽ khó thay thế khi kiểm thử.

Có thể tạo instance dùng chung ở điểm lắp ráp ứng dụng rồi truyền qua một hợp đồng nhỏ. Cách này làm rõ phụ thuộc mà không buộc lớp nghiệp vụ phải tự quản lý số lượng instance.

## 13. Khi nên dùng và lựa chọn khác

Singleton phù hợp khi có yêu cầu rõ về một instance dùng chung trong phạm vi đã xác định. Trong Python, một đối tượng tại cấp module hoặc một instance được truyền vào các thành phần thường là cách đơn giản hơn. Không cần thêm Singleton chỉ vì đối tượng được gọi là logger hay cấu hình.

## 14. Giới hạn và câu hỏi dễ nhầm

Ví dụ cơ bản chưa đồng bộ nhiều luồng, và cờ trong `__init__` không tự giải quyết cuộc đua khởi tạo. Khóa riêng bước `__new__` cũng chưa bao phủ toàn bộ việc khởi tạo trạng thái. Bài nâng cao khóa cả bước tạo và khởi tạo thông qua metaclass.

Instance dùng chung chỉ nằm trong phạm vi bộ nhớ Python đang chạy. Hai tiến trình hoặc hai máy chủ không tự chia sẻ cùng đối tượng nhờ Singleton. Singleton cũng không tự làm các thao tác đọc ghi dữ liệu trở nên an toàn khi chạy đồng thời.

Mẫu cơ bản không thiết kế cho phân cấp kế thừa. Bài nâng cao dùng bộ nhớ theo từng lớp để hai lớp khác nhau không nhận nhầm cùng instance. Việc sao chép và khôi phục từ dữ liệu tuần tự hóa cần quy ước riêng nếu ứng dụng có sử dụng.

## 15. Tài liệu gốc

Đối chiếu cơ chế cấp phát và khởi tạo với [Python Data Model: object.__new__](https://docs.python.org/3/reference/datamodel.html#object.__new__). Cơ chế khóa nằm trong [tài liệu threading](https://docs.python.org/3/library/threading.html#lock-objects). Các ví dụ trong bộ học chỉ dùng thư viện chuẩn và không cần dịch vụ bên ngoài.

## 16. Unit test và bài nâng cao

Unit test cơ bản kiểm tra định danh đối tượng và việc gọi constructor lần sau không xóa trạng thái đã đổi. Test đặt lại tham chiếu riêng để mỗi ca chạy độc lập. Đây là thao tác phục vụ kiểm thử, không phải API quản lý cấu hình cho ứng dụng.

[Bài nâng cao và kiểm thử nhiều luồng](bai_tap_nang_cao/11_singleton.py) dùng metaclass để chia sẻ một instance sau khi khởi tạo thành công cho mỗi lớp. Kiểm thử cho tám luồng cùng yêu cầu instance, hai lớp khác nhau, trạng thái được giữ lại và khả năng thử lại sau lỗi khởi tạo. Khóa này bảo vệ việc cấp instance, còn đồng bộ dữ liệu nghiệp vụ cần thiết kế riêng.

Chạy `python run_checks.py` để kiểm toàn bộ ví dụ tham khảo. Bộ kiểm không chạy bài tự làm trong `self-implement`.

## 17. Mindmap ôn vấn đáp

```text
Singleton: Creational
  -> Identity: first is second
  -> __new__: create or reuse
  -> __init__: guard repeated initialization
  -> Scope: one running Python memory context
  -> Trade-off: shared state and hidden dependencies
  -> Alternative: shared module object or dependency injection
```

Tự vẽ UML rồi giải thích đối tượng được tạo ở dòng nào. Sau đó bỏ cờ `_initialized`, dự đoán output trước khi chạy và so sánh với trường hợp hai đối tượng độc lập.
