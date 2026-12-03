# Phân tích và thiết kế: bãi đỗ xe điện

## 1. Input / Output

| Hàm / phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| make_lot | rows: int, cols: int | Mảng 2 chiều R x C chứa None | Kích thước <= 0 hoặc không phải int: ValueError Kích thước bãi không hợp lệ |
| find | lot: list[list], code: str | Bộ (hàng, cột) của xe | Không tìm thấy: None |
| park | lot: list[list], code: str | Bộ (hàng, cột) ô trống đầu tiên | Xe đã có hoặc bãi đầy: None (giữ nguyên bãi) |
| leave | lot: list[list], code: str | True nếu rời bãi thành công | Xe không có trong bãi: False |
| slot_number | lot: list[list], row: int, col: int | Số ô đếm từ 1 (int) | Ngoài phạm vi bãi: IndexError Ô ngoài bãi |
| occupancy | lot: list[list] | List số xe ở từng hàng | Hàng trống trả 0 |

## 2. Sơ đồ tham chiếu; kiểm chứng bằng is

Cách sai [[None] * 3] * 2:

    bad[0] ---\
               +--> [None, None, None]  (cả 2 hàng trỏ chung 1 list)
    bad[1] ---/

Cách đúng make_lot(2, 3):

    good[0] --> [None, None, None]  (list riêng cho hàng 0)
    good[1] --> [None, None, None]  (list riêng cho hàng 1)

Kiểm chứng bằng is:
- bad[0] is bad[1] cho kết quả True (dùng chung 1 list nên sửa hàng 0 làm đổi hàng 1).
- good[0] is good[1] cho kết quả False (hai list tách biệt hoàn toàn).

## 3. Công thức số ô và công thức ngược

- Từ (row, col) sang số ô (với cols là số cột): slot = row * cols + col + 1.
- Từ số ô slot sang (row, col): row = (slot - 1) // cols và col = (slot - 1) % cols.
- Kiểm tra với bãi 3 x 4 (cols = 4):
  - Ô (1, 0): 1 * 4 + 0 + 1 = 5. Ngược lại với slot = 5: row = 4 // 4 = 1, col = 4 % 4 = 0.
  - Ô (2, 3): 2 * 4 + 3 + 1 = 12. Ngược lại với slot = 12: row = 11 // 4 = 2, col = 11 % 4 = 3.

## 4. Số ô phải xét trong park; duyệt một lần

- Nếu gọi find để kiểm tra trùng rồi mới duyệt tìm ô trống: trường hợp xấu nhất (bãi đầy, xe chưa có) phải xét R * C ô để tìm trùng và thêm R * C ô để tìm chỗ trống, tổng là 2 * R * C ô.
- Cách duyệt một lần: duyệt bãi từ đầu đến cuối, dùng một biến nhớ vị trí ô trống đầu tiên gặp được; nếu suốt lượt không thấy mã xe trùng thì đỗ ngay vào ô trống đã nhớ.

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| make_lot | O(R * C) | O(R * C) cho chính bãi tạo ra |
| find | O(R * C) | O(1) |
| park | O(R * C) | O(1) |
| leave | O(R * C) | O(1) |
| slot_number | O(1) | O(1) |
| occupancy | O(R * C) | O(R) cho list kết quả |

Bộ nhớ lưu trữ của bãi: O(R * C).

## Nghiên cứu mở rộng

List lồng nhau và list phẳng: List lồng nhau lưu R list con độc lập nên truy cập tự nhiên theo lot[row][col], nhưng tốn thêm bộ nhớ cho R đối tượng list. List phẳng dồn toàn bộ R * C phần tử vào một list duy nhất và tính vị trí bằng công thức row * cols + col nên tiết kiệm bộ nhớ hơn.

| Cách lưu | Bộ nhớ (byte) | 1 triệu lần đọc (giây) |
|---|---|---|
| Lồng nhau | 96056 | 0.0339 |
| Phẳng | 80056 | 0.0479 |

Phiên bản Python và máy đo: Python 3.15.2, MSI GF65

Lựa chọn cho trạm sạc: Chọn list lồng nhau vì bãi đỗ xe chỉ có số lượng ô vừa phải, dùng lot[row][col] dễ đọc, dễ bảo trì theo từng hàng (như hàm occupancy) và đọc trực tiếp nhanh hơn khi không phải tính nhân cộng chỉ số mỗi lần truy cập.

Nguồn đã đọc:

1. Google AI
