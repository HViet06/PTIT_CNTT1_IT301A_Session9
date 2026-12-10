
"""Chương trình menu dòng lệnh đặt cọc CellphoneS."""

from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def main():
    customers = make_list()

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            print("1. Toàn bộ  2. Một trang 3 khách")

            try:
                view_choice = input("Chọn cách xem: ").strip()

                if view_choice == "1":
                    print(customers.to_text())
                    print(f"Tổng: {customers.count()} khách")

                elif view_choice == "2":
                    start = input("Từ vị trí: ")
                    result = page(customers, start)

                    for position, code in result:
                        print(f"{position}. {code}")

                else:
                    print("Lựa chọn không hợp lệ.")

            except ValueError as error:
                print("Lỗi:", error)

        elif choice == "2":
            try:
                code_text = input("Mã khách: ")
                code, position = deposit(customers, code_text)

                print(
                    f"Đã nhận cọc của {code}, vị trí {position}."
                )

            except ValueError as error:
                print("Lỗi:", error)

        elif choice == "3":
            try:
                code_text = input("Mã khách: ")
                position_text = input("Vị trí: ")

                code, position = prioritize(
                    customers,
                    code_text,
                    position_text
                )

                print(f"Đã chèn {code} vào vị trí {position}.")

            except ValueError as error:
                print("Lỗi:", error)

        elif choice == "4":
            try:
                position_text = input("Vị trí: ")

                code, position = cancel_at(
                    customers,
                    position_text
                )

                print(
                    f"Đã hủy suất của {code} (vị trí {position})."
                )

            except ValueError as error:
                print("Lỗi:", error)

        elif choice == "5":
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
