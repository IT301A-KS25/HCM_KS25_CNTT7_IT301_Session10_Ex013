# Phân tích và thiết kế: chờ giá giảm

## 1. Input / Output

| Hàm                         | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
| --------------------------- | ---------------------- | ----------------- | -------------------- |
| `wait_days_v1(prices)` | prices: list[int] – danh sách giá từng ngày | list[int] – số ngày phải chờ để gặp giá thấp hơn gần nhất; nếu không có thì trả về 0 | Danh sách rỗng [] → trả về [] |
| `wait_days_v2(prices)` | prices: list[int] – danh sách giá từng ngày | list[int] – kết quả giống wait_days_v1 | Danh sách rỗng [] → trả về [] |
| `wait_message(prices, day)` | prices: list[int]; day: int – ngày cần xem, tính từ 1 | str – thông báo giá và số ngày chờ, hoặc thông báo chưa có ngày rẻ hơn | day không phải số nguyên, nhỏ hơn 1 hoặc lớn hơn số ngày → "Ngày không hợp lệ." |

## 2. Giải pháp 1
Ý tưởng:
- Duyệt từng ngày trong danh sách.
- Với mỗi ngày, duyệt các ngày phía sau để tìm ngày đầu tiên có giá thấp hơn.
- Nếu tìm thấy, lấy vị trí ngày tìm thấy trừ vị trí ngày hiện tại.
- Nếu không tìm thấy, kết quả là 0.

Minh họa trên ví dụ ở mục 1:
prices = [129000, 125000, 135000, 140000, 119000, 119000, 139000, 99000]
- Ngày 1: giá 129.000 → ngày 2 có giá 125.000 → chờ 1 ngày.
- Ngày 2: giá 125.000 → ngày 5 có giá 119.000 → chờ 3 ngày.
- Ngày 3: giá 135.000 → ngày 5 có giá 119.000 → chờ 2 ngày.
- Ngày 4: giá 140.000 → ngày 5 có giá 119.000 → chờ 1 ngày.
- Ngày 5: giá 119.000 → ngày 6 bằng giá, ngày 7 cao hơn, ngày 8 thấp hơn → chờ 3 ngày.

Mã giả:
Tạo danh sách kết quả rỗng
Với mỗi ngày i:
    wait = 0
    Duyệt các ngày j phía sau i:
        Nếu giá ngày j < giá ngày i:
            wait = j - i
            Dừng vòng lặp
    Thêm wait vào kết quả
Trả về kết quả

## 3. Giải pháp 2
Ý tưởng:
Sử dụng ngăn xếp đơn điệu (Monotonic Stack) để tìm ngày có giá thấp hơn gần nhất.
- Duyệt danh sách giá từ cuối về đầu.
- Stack lưu vị trí các ngày có thể là ngày giá thấp hơn.
- Nếu giá ở đỉnh stack lớn hơn hoặc bằng giá hiện tại thì loại bỏ.
- Nếu stack còn phần tử, phần tử ở đỉnh là ngày gần nhất có giá thấp hơn.
- Nếu stack rỗng, kết quả là 0.
- Đưa vị trí ngày hiện tại vào stack.

Minh họa trên ví dụ ở mục 1:
prices = [129000, 125000, 135000, 140000, 119000, 119000, 139000, 99000]
Duyệt từ ngày 8 về ngày 1:
- Ngày 8: chưa có ngày phía sau → 0.
- Ngày 7: ngày 8 thấp hơn → 1.
- Ngày 6: ngày 7 cao hơn, ngày 8 thấp hơn → 2.
- Ngày 5: ngày 6 bằng giá, bỏ ngày 6; ngày 8 thấp hơn → 3.
- Tiếp tục thực hiện tương tự cho các ngày còn lại.

Mã giả:
Tạo danh sách kết quả gồm toàn số 0
Tạo stack rỗng
Duyệt từng ngày i từ cuối về đầu:
    Trong khi stack không rỗng
        và giá tại đỉnh stack >= giá ngày i:
            Xóa phần tử ở đỉnh stack
    Nếu stack không rỗng:
        kết quả[i] = vị trí đỉnh stack - i
    Đưa i vào stack
Trả về kết quả


## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
| ---------- | ------------------ | ------------------ | --------------- | --------------- |
| 100 | 0.000167 | 0.000025 | 4950 | 99 |
| 1000 | 0.021338 | 0.000560 | 499500 | 999 |
| 10000 | 6.055972 | 0.001035 | 49995000 | 9999 |

- Python: 3.14.5
- Hệ điều hành: Windows 11

## 5. So sánh

| Tiêu chí             | Giải pháp 1 | Giải pháp 2 |
| -------------------- | ----------- | ----------- |
| Thời gian (Big-O)    | O(n^2) | O(n) |
| Bộ nhớ phụ (Big-O)   | O(n) | O(n) |
| Kết quả đo           | Chậm hơn khi dữ liệu lớn | Nhanh hơn khi dữ liệu lớn |
| Dễ đọc, dễ bảo trì   | Dễ hiểu, dễ viết | Khó hiểu hơn do sử dụng stack |
| Phù hợp với bối cảnh | Danh sách nhỏ, cần cách làm đơn giản | Danh sách lớn, cần tối ưu tốc độ |

Giải pháp được chọn và lý do: Chọn giải pháp 2 vì có độ phức tạp thời gian O(n), nhanh hơn giải pháp 1 O(n^2) khi số lượng ngày tăng. Mỗi vị trí được đưa vào stack và lấy ra tối đa một lần.

## 6. Chạy tay

| Ngày | Giải pháp 1 | Giải pháp 2 |
| ---- | ----------- | ----------- |
| 1	| 1	| 1
| 2	| 3	| 3
| 3	| 2	| 2
| 4	| 1	| 1
| 5	| 3	| 3
| 6	| 2	| 2
| 7	| 1	| 1
| 8	| 0	| 0

Số phép so sánh:
- Giải pháp 1: 13 phép so sánh giá.
- Giải pháp 2: 11 lần kiểm tra điều kiện trong vòng while (bao gồm cả lần kiểm tra cuối cùng không thỏa mãn ở mỗi lượt).