
import platform

from lenh_cho import (
    make_line,
    money,
    submit,
    pending_total,
    process,
    bench_drain,
    memory_per_item
)

SIZES = (10000, 20000, 40000)


def show_menu():
    """In menu chính."""
    print()
    print("===== AGRIBANK - LỆNH CHUYỂN TIỀN CHỜ XỬ LÝ =====")
    print("1. Xem lệnh chờ")
    print("2. Nhập lệnh")
    print("3. Xử lý lệnh")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def show_pending(line):
    """Hiển thị toàn bộ lệnh đang chờ và tổng tiền."""
    current = line.head

    while current is not None:
        code, account, amount = current.value
        print(f"{code} | {account} | {money(amount)}")
        current = current.next

    print(f"Tổng: {line.size} lệnh, {money(pending_total(line))}")


def show_benchmark():
    """Đo thời gian và bộ nhớ."""
    print("Phiên bản Python:", platform.python_version())
    print("n | pop(0) (ms) | remove_first (ms)")

    rows = bench_drain(SIZES)

    for n, list_ms, linked_ms in rows:
        print(f"{n} | {list_ms:.1f} | {linked_ms:.1f}")

    slot_size, node_size = memory_per_item()

    print(
        f"Bộ nhớ mỗi phần tử: list {slot_size:g} byte, "
        f"node {node_size} byte"
    )

    difference = (node_size - slot_size) * 40000 / 1024
    print(f"Chênh lệch với 40.000 phần tử: khoảng {difference:.1f} KiB")


def main():
    """Vòng lặp menu chính."""
    line = make_line()

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            show_pending(line)

        elif choice == "2":
            try:
                account = input("Tài khoản nhận: ")
                amount = input("Số tiền: ")

                order = submit(line, account, amount)
                code, _, amount_value = order

                print(
                    f"Đã nhập {code}: {money(amount_value)}. "
                    f"Còn {line.size} lệnh chờ."
                )
            except ValueError as error:
                print("Lỗi:", error)

        elif choice == "3":
            try:
                k_text = input("Số lệnh cần xử lý: ")
                processed = process(line, k_text)

                for code, account, amount in processed:
                    print(f"Đã xử lý {code}: {money(amount)}")

                print(f"Còn {line.size} lệnh chờ.")
            except ValueError as error:
                print("Lỗi:", error)

        elif choice == "4":
            show_benchmark()

        elif choice == "5":
            print("Agribank cảm ơn quý khách!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
