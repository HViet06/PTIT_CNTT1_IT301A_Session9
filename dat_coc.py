
"""
Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS.
"""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        current = self.head
        total = 0

        while current is not None:
            total += 1
            current = current.next

        return total

    def add_last(self, value):
        node = Node(value)

        if self.head is None:
            self.head = node
            self.tail = node
        else:
            # Nối node mới sau tail.
            self.tail.next = node
            self.tail = node

    def get(self, index):
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")

        current = self.head
        position = 0

        while current is not None:
            if position == index:
                return current.value

            current = current.next
            position += 1

        raise IndexError("Chỉ số ngoài phạm vi")

    def insert_at(self, index, value):
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")

        if index == 0:
            node = Node(value, self.head)
            self.head = node

            if self.tail is None:
                self.tail = node

            return

        previous = self.head
        position = 0

        while previous is not None and position < index - 1:
            previous = previous.next
            position += 1

        if previous is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        # Chèn node mới vào sau previous.
        node = Node(value, previous.next)
        previous.next = node

        # Nếu chèn sau node cuối, cập nhật tail.
        if node.next is None:
            self.tail = node

    def remove_at(self, index):
        if index < 0 or self.head is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        if index == 0:
            removed = self.head
            self.head = self.head.next

            if self.head is None:
                self.tail = None

            return removed.value

        previous = self.head
        position = 0

        while previous.next is not None and position < index - 1:
            previous = previous.next
            position += 1

        if previous.next is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        # Bỏ node cần xóa khỏi chuỗi liên kết.
        removed = previous.next
        previous.next = removed.next

        # Nếu xóa node cuối, cập nhật tail.
        if removed is self.tail:
            self.tail = previous

        return removed.value


def make_list():
    """Có sẵn."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    code = text.strip().upper()

    if len(code) != 5 or not code.startswith("KH") or not code[2:].isdigit():
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    current = customers.head

    while current is not None:
        if current.value == code:
            raise ValueError(f"Khách {code} đã có trong danh sách")

        current = current.next

    return code


def parse_position(text, largest):
    try:
        position = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Vị trí phải là số nguyên")

    if position < 1 or position > largest:
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")

    return position


def deposit(customers, text):
    code = check_code(customers, text)

    position = customers.count() + 1
    customers.add_last(code)

    return code, position


def prioritize(customers, text, position_text):
    # Kiểm tra mã trước vị trí.
    code = check_code(customers, text)

    position = parse_position(
        position_text,
        customers.count() + 1
    )

    customers.insert_at(position - 1, code)

    return code, position


def cancel_at(customers, position_text):
    total = customers.count()

    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")

    position = parse_position(position_text, total)

    code = customers.remove_at(position - 1)

    return code, position


def page(customers, start_text):
    total = customers.count()
    start = parse_position(start_text, total)

    result = []
    current = customers.head
    position = 1

    # Đi đến node bắt đầu.
    while current is not None and position < start:
        current = current.next
        position += 1

    # Lấy tối đa 3 khách.
    count = 0

    while current is not None and count < PAGE_SIZE:
        result.append((position, current.value))
        current = current.next
        position += 1
        count += 1

    return result
