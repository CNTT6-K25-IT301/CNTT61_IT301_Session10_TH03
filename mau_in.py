
"""Nghiệp vụ kiểm tra mẫu in hóa đơn trên Sapo."""

PAIRS = {")": "(", "]": "[", "}": "{"}


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedStack:
    """Ngăn xếp cài bằng danh sách liên kết: đỉnh là head."""

    def __init__(self):
        self.head = None
        self._size = 0

    def push(self, value):
        self.head = Node(value, self.head)
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")

        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")

        return self.head.value

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size


def check_template(text):
    """Kiểm tra mẫu in và trả về lỗi đầu tiên nếu có."""

    stack = LinkedStack()
    in_quotes = False
    quote_position = 0

    for position, char in enumerate(text, start=1):

        # Xử lý dấu nháy kép.
        if char == '"':
            if not in_quotes:
                in_quotes = True
                quote_position = position
            else:
                in_quotes = False
            continue

        # Bỏ qua nội dung bên trong nháy kép.
        if in_quotes:
            continue

        # Gặp ngoặc mở thì đưa vào ngăn xếp.
        if char in "([{":
            stack.push((char, position))

        # Gặp ngoặc đóng thì kiểm tra.
        elif char in ")]}":

            if stack.is_empty():
                return f"Vị trí {position}: dấu '{char}' không có dấu mở"

            open_char, open_position = stack.peek()

            if open_char != PAIRS[char]:
                return (
                    f"Vị trí {position}: dấu '{char}' không khớp "
                    f"với '{open_char}' ở vị trí {open_position}"
                )

            stack.pop()

    # Kiểm tra nháy kép chưa đóng.
    if in_quotes:
        return f"Vị trí {quote_position}: dấu nháy kép chưa được đóng"

    # Kiểm tra ngoặc mở chưa đóng.
    if not stack.is_empty():
        open_char, open_position = stack.peek()
        return f"Vị trí {open_position}: dấu '{open_char}' chưa được đóng"

    return None


def is_balanced(text):
    """Trả về True nếu mẫu in hợp lệ."""
    return check_template(text) is None


def clean(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu; rỗng hoặc dài hơn 200 ký tự báo ValueError("Mẫu in phải có từ 1 đến 200 ký tự")."""
    text = text.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("Mẫu in phải có từ 1 đến 200 ký tự")
    return text


def add_template(templates, text):
    """Thêm mẫu hợp lệ vào danh sách mẫu in."""

    text = clean(text)
    error = check_template(text)

    if error is not None:
        raise ValueError(error)

    templates.append(text)
    return text


def make_templates():
    """Có sẵn. Các mẫu đang dùng."""
    return [
        "Khách: {ten_khach} - Đơn [ma_don]",
        "Tổng tiền: (tong_tien) đồng",
        'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}'
    ]
