
# PHÂN TÍCH LONG CHAU COUNTER CLI

## 1. Phân tích Input và Output

### Chức năng 1: Xem quầy thuốc

Input:
- Không cần nhập dữ liệu.

Output:
- Hiển thị mã thuốc, tên thuốc và số hộp.
- Hiển thị size, capacity và copies.

Trường hợp đặc biệt:
- Nếu có ô trống trong mảng thì không hiển thị ô None.
- Chỉ hiển thị các phần tử từ vị trí 0 đến size - 1.

### Chức năng 2: Nhập thuốc

Input:
- Mã thuốc.
- Tên thuốc.
- Số hộp.

Output:
- Nếu mã đã tồn tại thì cộng thêm số hộp.
- Nếu mã chưa tồn tại thì thêm thuốc vào cuối mảng.

Các trường hợp sai:
- Mã thuốc không đúng định dạng.
- Tên thuốc mới bị bỏ trống.
- Số hộp không phải số nguyên dương.

Nếu dữ liệu sai thì không thay đổi quầy thuốc.

### Chức năng 3: Tra cứu thuốc

Input:
- Mã thuốc cần tìm.

Output:
- Nếu tìm thấy thì in vị trí, tên thuốc, số hộp và số lần so sánh.
- Nếu không tìm thấy thì thông báo không có thuốc và số lần so sánh.

### Chức năng 4: Bán thuốc

Input:
- Mã thuốc.
- Số hộp cần bán.

Output:
- Nếu mã tồn tại và đủ hàng thì trừ số hộp.
- Nếu mã không tồn tại thì thông báo lỗi.
- Nếu số hộp bán lớn hơn số hộp đang có thì không thực hiện bán.

### Chức năng 5: Thoát

Input:
- Chọn số 5.

Output:
- In thông báo thoát và kết thúc chương trình.

## 2. Luồng chương trình

1. Tạo quầy thuốc bằng make_shelf().
2. Hiển thị menu.
3. Nhận lựa chọn của người dùng.
4. Kiểm tra lựa chọn.
5. Gọi chức năng tương ứng.
6. Kiểm tra dữ liệu đầu vào.
7. Cập nhật quầy thuốc nếu dữ liệu hợp lệ.
8. Hiển thị lại menu.
9. Kết thúc khi chọn số 5.

## 3. Phân tích mảng động

Capacity ban đầu bằng 1.

Khi mảng đầy:
- Tạo mảng mới có capacity gấp đôi.
- Chép toàn bộ phần tử cũ sang mảng mới.
- Cập nhật capacity.
- Tăng copies theo số phần tử đã chép.

Bảng sau mỗi lần thêm:

| Số thuốc | Size | Capacity | Copies |
|---|---:|---:|---:|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 4 | 3 |
| 4 | 4 | 4 | 3 |
| 5 | 5 | 8 | 7 |
| 6 | 6 | 8 | 7 |
| 7 | 7 | 8 | 7 |
| 8 | 8 | 8 | 7 |
| 9 | 9 | 16 | 15 |

Tổng số lần chép khi thêm 9 thuốc:

1 + 2 + 4 + 8 = 15 lần.

Với n phần tử, tổng số lần chép tối đa là:

1 + 2 + 4 + ... + 2^k.

Tổng này nhỏ hơn 2n nên số lần chép có độ lớn O(n).

Do đó, khi thêm nhiều phần tử, trung bình mỗi lần append chỉ mất O(1).

## 4. Phân tích find

Hàm find tìm kiếm tuần tự từ đầu mảng.

- Mã ở đầu: 1 lần so sánh.
- Mã ở cuối: size lần so sánh.
- Mã không tồn tại: size lần so sánh.

Độ phức tạp:
- Trường hợp tốt nhất: O(1).
- Trường hợp xấu nhất: O(n).

## 5. Phân tích độ phức tạp

| Hàm | Trường hợp | Big-O |
|---|---|---|
| append | Không đổi vùng | O(1) |
| append | Có đổi vùng | O(n) |
| append | Trung bình | O(1) |
| find | Tìm kiếm | O(n) |
| items | Duyệt toàn bộ | O(n) |

## 6. Kết luận

DrugArray sử dụng mảng động để lưu trữ danh sách thuốc.

Khi capacity đầy, mảng sẽ tự động tăng gấp đôi để tiếp tục lưu trữ.

Cách làm này giúp tiết kiệm bộ nhớ khi số thuốc ít và vẫn đảm bảo tốc độ thêm phần tử trung bình là O(1).

Các chức năng nhập, tìm kiếm, xem quầy và bán thuốc được tách riêng để dễ kiểm tra và bảo trì.
