# Phân tích và thiết kế: lệnh chờ Agribank

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Xem lệnh chờ | Không có | In từng lệnh, tổng số lệnh và tổng tiền | Danh sách rỗng thì tổng bằng 0 |
| Nhập lệnh | Tài khoản nhận, số tiền | Tạo mã LC tiếp theo, thêm cuối hàng đợi | Tài khoản sai: `Số tài khoản phải gồm 13 chữ số`; tiền sai: `Số tiền phải là số nguyên từ 10.000 đến 500.000.000` |
| Xử lý lệnh | Số lệnh k | Lấy tối đa k lệnh từ đầu, đúng thứ tự nhập | k sai: `Số lệnh phải là số nguyên dương`; hàng đợi rỗng: `Không có lệnh chờ xử lý` |
| Đo so sánh | n = 10.000, 20.000, 40.000 | In thời gian lấy hết bằng list và linked list, bộ nhớ mỗi phần tử | Không có dữ liệu nhập |
| Thoát | Chọn 5 | In `Agribank cảm ơn quý khách!` | Lựa chọn khác 1–5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo hàng đợi bằng `make_line()`, gồm 4 lệnh mẫu.
2. Hiển thị menu và nhận lựa chọn.
3. Nếu chọn xem: duyệt từ `head`, in từng lệnh và tính tổng tiền.
4. Nếu chọn nhập: kiểm tra tài khoản và số tiền, cấp mã mới rồi thêm node vào `tail`.
5. Nếu chọn xử lý: kiểm tra k, lấy lần lượt node ở `head`, cập nhật `size`. Khi hàng đợi rỗng, đặt cả `head` và `tail` về `None`.
6. Nếu chọn đo: tạo sẵn dữ liệu bên ngoài vùng đo thời gian, sau đó đo riêng thao tác lấy hết phần tử.
7. Nếu chọn thoát: in lời chào và kết thúc chương trình.

## 3. Thời gian

| Thao tác | List | Danh sách liên kết | Lý do |
|---|---|---|---|
| Lấy một phần tử ở đầu | O(n) | O(1) | `pop(0)` phải dịch các phần tử còn lại; linked list chỉ đổi `head` |
| Lấy hết n phần tử | O(n²) | O(n) | List dịch chuyển nhiều lần; linked list lấy mỗi node trong thời gian hằng số |

Phiên bản Python, máy đo: xem kết quả thực tế khi chạy chức năng 4.

| n | pop(0) (ms) | remove_first (ms) |
|---|---:|---:|
| 10.000 | Điền kết quả chạy | Điền kết quả chạy |
| 20.000 | Điền kết quả chạy | Điền kết quả chạy |
| 40.000 | Điền kết quả chạy | Điền kết quả chạy |

Khi n tăng gấp đôi, thời gian `pop(0)` thường tăng gần 4 lần do độ phức tạp O(n²). Thời gian `remove_first` thường tăng gần 2 lần do độ phức tạp O(n).

## 4. Bộ nhớ

- Một ô list: tính bằng `(getsizeof([0] * 1000) - getsizeof([])) / 1000`.
- Một node: tính bằng `getsizeof(Node(0)) + getsizeof(Node(0).__dict__)`.
- Node tốn bộ nhớ hơn vì ngoài tham chiếu đến dữ liệu, mỗi node còn có tham chiếu `next` và phần bộ nhớ quản lý thuộc tính của đối tượng.
- Với 40.000 phần tử, phần chênh lệch bộ nhớ được tính bằng `(node - slot) * 40000 / 1024` KiB.

Các số byte cụ thể được chương trình đo trực tiếp trên máy đang chạy, không cố định giữa các phiên bản Python và môi trường.

## 5. Kết luận

Danh sách liên kết đơn phù hợp với hàng đợi chuyển tiền vì thêm cuối và lấy đầu đều có độ phức tạp O(1), không phải dịch chuyển hàng loạt phần tử như list khi dùng `pop(0)`. Đổi lại, mỗi node tiêu tốn nhiều bộ nhớ hơn một ô list.

Với hệ thống Agribank thường xuyên thêm và xử lý lệnh theo thứ tự FIFO, linked list giúp cải thiện thời gian xử lý khi số lượng lệnh lớn. Cần cân nhắc chi phí bộ nhớ tăng thêm khi triển khai với lượng dữ liệu rất lớn.