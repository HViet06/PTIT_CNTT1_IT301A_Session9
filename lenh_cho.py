
import sys
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class OrderLine:
    """Danh sách liên kết đơn có head, tail, size và số mã đã cấp."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.issued = 0

    def add_last(self, value):
        """Thêm node vào cuối hàng đợi trong O(1)."""
        node = Node(value)

        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

        self.size += 1

    def remove_first(self):
        """Lấy node đầu hàng đợi trong O(1)."""
        if self.head is None:
            raise IndexError("danh sách rỗng, không có phần tử để lấy")

        removed = self.head
        self.head = self.head.next
        self.size -= 1

        # Nếu vừa lấy node cuối cùng, đưa hàng đợi về trạng thái rỗng.
        if self.head is None:
            self.tail = None

        return removed.value


def money(value):
    """Có sẵn. 2500000 -> '2.500.000đ'."""
    return f"{value:,}".replace(",", ".") + "đ"


def submit(line, account_text, amount_text):
    """Kiểm tra dữ liệu, cấp mã mới và thêm lệnh vào cuối hàng đợi."""
    account = account_text.strip()
    amount_value = amount_text.strip()

    if len(account) != 13 or not account.isdigit():
        raise ValueError("Số tài khoản phải gồm 13 chữ số")

    if not amount_value.isdigit():
        raise ValueError(
            "Số tiền phải là số nguyên từ 10.000 đến 500.000.000"
        )

    amount = int(amount_value)

    if amount < 10000 or amount > 500000000:
        raise ValueError(
            "Số tiền phải là số nguyên từ 10.000 đến 500.000.000"
        )

    # Chỉ tăng số mã sau khi dữ liệu đã hợp lệ.
    line.issued += 1
    code = f"LC{line.issued:04d}"

    order = (code, account, amount)
    line.add_last(order)

    return order


def make_line():
    """Có sẵn. Danh sách mẫu 4 lệnh."""
    line = OrderLine()

    for account, amount in [
        ("1500201234567", "2500000"),
        ("3100205551234", "15000000"),
        ("1500209876543", "750000"),
        ("5400201112223", "120000000")
    ]:
        submit(line, account, amount)

    return line


def pending_total(line):
    """Tính tổng tiền các lệnh đang chờ."""
    total = 0
    current = line.head

    while current is not None:
        total += current.value[2]
        current = current.next

    return total


def process(line, k_text):
    """Xử lý tối đa k lệnh theo thứ tự nhập."""
    try:
        k_value = k_text.strip()

        if not k_value.isdigit():
            raise ValueError

        k = int(k_value)

        if k <= 0:
            raise ValueError
    except (ValueError, AttributeError):
        raise ValueError("Số lệnh phải là số nguyên dương")

    if line.size == 0:
        raise ValueError("Không có lệnh chờ xử lý")

    processed = []
    count = min(k, line.size)

    # Lấy lần lượt ở đầu hàng đợi.
    for _ in range(count):
        processed.append(line.remove_first())

    return processed


def bench_drain(sizes, number=1):
    """
    Đo thời gian lấy hết phần tử bằng pop(0) và remove_first.
    Dữ liệu được dựng trước khi bắt đầu tính giờ.
    Trả về các tuple (n, thời gian list, thời gian linked list).
    """
    rows = []

    for n in sizes:
        # Dựng dữ liệu bên ngoài vùng đo thời gian.
        list_cases = [[i for i in range(n)] for _ in range(number)]

        linked_cases = []
        for _ in range(number):
            line = OrderLine()
            for i in range(n):
                line.add_last(i)
            linked_cases.append(line)

        # Chỉ đo thao tác lấy hết phần tử.
        def drain_lists():
            for values in list_cases:
                while values:
                    values.pop(0)

        def drain_linked():
            for line in linked_cases:
                while line.size > 0:
                    line.remove_first()

        list_time = timeit.timeit(drain_lists, number=1)
        linked_time = timeit.timeit(drain_linked, number=1)

        # Quy đổi sang mili giây và tính trung bình mỗi lượt.
        list_ms = list_time * 1000 / number
        linked_ms = linked_time * 1000 / number

        rows.append((n, list_ms, linked_ms))

    return rows


def memory_per_item():
    """Đo bộ nhớ một ô list và một node theo đúng công thức đề bài."""
    slot_size = (
        sys.getsizeof([0] * 1000) - sys.getsizeof([])
    ) / 1000

    sample = Node(0)
    node_size = (
        sys.getsizeof(sample) + sys.getsizeof(sample.__dict__)
    )

    return slot_size, node_size
