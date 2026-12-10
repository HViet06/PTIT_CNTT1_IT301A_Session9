1. Input / Output
Chức năng	Dữ liệu nhập	Kết quả khi hợp lệ	Trường hợp lỗi
count()	Không có	Số node trong danh sách (int)	Danh sách rỗng trả về 0
add_last(value)	Mã khách (str)	Thêm khách vào cuối	Danh sách rỗng thì head và tail cùng trỏ node mới
get(index)	Chỉ số (int, bắt đầu từ 0)	Giá trị node tại vị trí đó	IndexError("Chỉ số ngoài phạm vi")
insert_at(index, value)	Chỉ số và mã khách	Chèn node vào vị trí yêu cầu	Báo IndexError nếu index ngoài 0..n
remove_at(index)	Chỉ số (int)	Xóa và trả về mã khách	Báo IndexError nếu index ngoài 0..n-1
check_code()	Danh sách và mã khách (str)	Mã chuẩn hóa dạng KH123	Mã sai định dạng hoặc mã đã tồn tại
parse_position()	Chuỗi vị trí và giới hạn (str, int)	Vị trí hợp lệ (int)	Không phải số nguyên hoặc ngoài giới hạn
deposit()	Danh sách và mã khách	Thêm cuối, trả về (mã, vị trí)	Mã sai hoặc trùng
prioritize()	Danh sách, mã khách, vị trí	Chèn ưu tiên, trả về (mã, vị trí)	Kiểm tra mã trước, vị trí sau
cancel_at()	Danh sách và vị trí	Xóa khách, trả về (mã, vị trí)	Danh sách rỗng hoặc vị trí sai
page()	Danh sách và vị trí bắt đầu	List tối đa 3 cặp (vị trí, mã)	Vị trí không hợp lệ
to_text()	Không có	Chuỗi danh sách liên kết	Danh sách rỗng trả về None

Các thông báo lỗi cần đúng:
- Mã khách phải có dạng KH và 3 chữ số
- Khách KH102 đã có trong danh sách
- Vị trí phải là số nguyên
- Vị trí phải từ 1 đến n
- Danh sách đặt cọc đang trống
2. Luồng chương trình
1. Khởi tạo danh sách mẫu gồm KH101 đến KH105.
2. Hiển thị menu chính với 5 chức năng.
3. Người dùng chọn chức năng:
   - 1: Chọn xem toàn bộ hoặc xem một trang 3 khách.
   - 2: Nhập mã khách, kiểm tra hợp lệ rồi thêm vào cuối.
   - 3: Nhập mã khách, kiểm tra mã trước, sau đó nhập vị trí và chèn.
   - 4: Kiểm tra danh sách, nhập vị trí rồi hủy suất.
   - 5: Thông báo thoát và kết thúc chương trình.
4. Nếu dữ liệu nhập sai, in thông báo lỗi và quay lại menu.
5. Nếu lựa chọn menu sai, in thông báo tương ứng và tiếp tục vòng lặp.
3. Sơ đồ con trỏ khi chèn, hủy
Chèn vào vị trí 1:

Trước:
head
 |
 A -> B -> C -> None


Sau:
head
 |
 X -> A -> B -> C -> None


Cập nhật head = X. Nếu danh sách rỗng, tail = X.

Chèn vào giữa:

Trước:
A -> B -> C -> None


Sau khi chèn X giữa A và B:
A -> X -> B -> C -> None


Cập nhật X.next = B, sau đó A.next = X.

Chèn vào cuối:

Trước:
head          tail
 |             |
 A -> B -> C -> None


Sau:
head               tail
 |                   |
 A -> B -> C -> X -> None


Cập nhật C.next = X, sau đó tail = X.

Hủy vị trí n (node cuối):

Trước:
A -> B -> C -> D -> None
              ^
           tail mới


Sau:
A -> B -> C -> None
         |
        tail


Cập nhật C.next = None, tail = C.

Nếu hủy node duy nhất, cả head và tail đều trở thành None.
4. Số node đi qua và Big-O
Phương thức	Số node đi qua (vị trí k)	Big-O
get(k)	k + 1 node	O(n)
insert_at(k)	Tối đa k node	O(n)
remove_at(k)	Tối đa k + 1 node	O(n)
page(start)	Tối đa start - 1 + 3 node	O(n)

- get: phải duyệt từ head đến node cần tìm.
- insert_at: phải tìm node đứng trước vị trí chèn.
- remove_at: phải tìm node đứng trước node cần xóa.
- page: phải đi đến vị trí bắt đầu rồi lấy tối đa 3 node.
5. So với list Python
- Danh sách liên kết đơn: Chèn vào vị trí đầu chỉ cần tạo node mới, nối next và cập nhật head, độ phức tạp O(1).
- List Python: Chèn vào vị trí đầu phải dịch chuyển các phần tử hiện có sang phải, độ phức tạp O(n).
- Danh sách liên kết đơn tiết kiệm thao tác dịch chuyển dữ liệu nhưng muốn truy cập một vị trí bất kỳ phải duyệt từ đầu danh sách.