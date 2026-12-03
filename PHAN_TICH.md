# Phân tích và thiết kế: tiền điện bậc thang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | sub_choice, raw_code (kiểu str) | Cách 1 in từng hộ <mã> | <tên> | <kWh> kWh | <tiền>; Cách 2 in từng dòng Bậc <i>: <kWh> kWh = <tiền> | Hộ dùng 0 kWh in Tháng này không dùng điện.; mã không có in Lỗi: Không có khách hàng <MÃ>; menu phụ sai in Lựa chọn không hợp lệ. |
| 2 | raw_code, raw_reading (kiểu str) | Đã ghi <mã>: <kWh> kWh, <tiền>. | Lỗi: Không có khách hàng <MÃ>; Lỗi: Chỉ số phải là số nguyên không âm; Lỗi: Chỉ số mới không được nhỏ hơn chỉ số cũ (<cũ>) |
| 3 | Không cần nhập thêm | Tổng tiền điện cả tổ: <tổng tiền> | Danh sách hộ rỗng trả về 0đ |
| 4 | Không cần nhập thêm | Dùng nhiều nhất: <mã> - <tên> (<kWh> kWh), bằng nhau lấy hộ đứng trước | Danh sách hộ rỗng in Chưa có hộ khách hàng nào. |
| Menu | choice (kiểu str) | Chạy chức năng 1 đến 4, chọn 5 in Đã chốt sổ ghi điện. Tạm biệt! và dừng | Nhập sai (chữ, số ngoài 1-5, Enter trống) in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và hỏi lại |

## 2. Luồng chương trình

1. Gọi make_customers() để tạo danh sách customers ban đầu.
2. Chạy vòng lặp vô hạn while True:
   - Gọi show_menu() hiển thị 5 chức năng.
   - Đọc lựa chọn choice người dùng nhập từ bàn phím.
   - Nếu choice là 1: gọi view_menu(customers) hỏi chọn 1 (in toàn bộ hộ qua bill) hoặc 2 (hỏi mã hộ, kiểm tra tồn tại, nếu 0 kWh báo không dùng điện, ngược lại gọi breakdown để in chi tiết từng bậc).
   - Nếu choice là 2: đọc mã khách hàng và chỉ số mới, gọi update_reading để kiểm tra và cập nhật; nếu hợp lệ thì in số kWh và tiền điện mới, nếu dính ValueError thì bắt lỗi và in Lỗi: kèm thông báo.
   - Nếu choice là 3: gọi total_bill(customers, TIERS) tính tổng đệ quy và in ra màn hình.
   - Nếu choice là 4: gọi top_user(customers) tìm hộ tiêu thụ nhiều nhất và in thông tin hộ đó.
   - Nếu choice là 5: in thông báo chốt sổ và dùng break để kết thúc vòng lặp.
   - Trường hợp khác: báo lựa chọn không hợp lệ và lặp lại menu.

## 3. Bốn hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| bill | kwh <= 0 hoặc hết danh sách bậc tiers thì trả về 0 | Lấy bậc đầu tiên (limit, price); nếu là bậc cuối (limit là None) hoặc kwh <= limit thì trả về kwh * price; ngược lại tính limit * price + bill(kwh - limit, tiers[1:]) | Mỗi lần gọi giảm kwh đi limit và bớt 1 bậc trong tiers nên chắc chắn hết kWh hoặc chạm bậc cuối |
| breakdown | kwh <= 0 hoặc hết tiers thì trả về danh sách rỗng [] | Nếu ở bậc cuối hoặc kwh <= limit thì trả về [(level, kwh, kwh * price)]; ngược lại nối [(level, limit, limit * price)] với breakdown(kwh - limit, tiers[1:], level + 1) | Số kWh còn lại giảm dần và danh sách tiers ngắn đi 1 bậc sau mỗi lượt gọi nên chắc chắn dừng |
| total_bill | Danh sách customers rỗng thì trả về 0 | Tính tiền điện hộ đầu tiên bill(usage(customers[0]), tiers) cộng với total_bill(customers[1:], tiers) | Danh sách customers bớt đi 1 phần tử ở đầu sau mỗi lần gọi nên chắc chắn về rỗng |
| top_user | Danh sách rỗng trả về None; danh sách còn 1 hộ trả về customers[0] | Tìm hộ dùng nhiều nhất ở phần còn lại rest_top = top_user(customers[1:]), so sánh usage(customers[0]) >= usage(rest_top) để giữ hộ đứng trước nếu bằng nhau | Danh sách customers giảm đi 1 hộ sau mỗi lần gọi nên chắc chắn rút về độ dài 1 |

Chạy tay bill(230, TIERS):

| Tầng | kWh còn lại | Bậc | kWh tính ở bậc | Tiền bậc |
|---|---|---|---|---|
| 1 | 230 | Bậc 1 (50 kWh, giá 1.893) | 50 | 94.650đ |
| 2 | 180 | Bậc 2 (50 kWh, giá 1.956) | 50 | 97.800đ |
| 3 | 130 | Bậc 3 (100 kWh, giá 2.271) | 100 | 227.100đ |
| 4 | 30 | Bậc 4 (100 kWh, giá 2.860) | 30 | 85.800đ |

## 4. Độ sâu đệ quy

- Hàm bill(kwh, tiers) gọi đệ quy theo từng bậc giá chứ không gọi theo từng kWh, nên độ sâu đệ quy chỉ phụ thuộc vào số bậc của bảng giá (tối đa 6 tầng với bảng TIERS hiện tại, kể cả khi hộ dùng tới 100.000 kWh).
- Hàm total_bill(customers, tiers) duyệt đệ quy qua từng hộ gia đình trong danh sách nên độ sâu đệ quy phụ thuộc trực tiếp vào số lượng hộ n (cần n + 1 tầng gọi trên call stack).
- Nếu tổ dân phố có 2.000 hộ, hàm total_bill (và cả top_user) sẽ cần 2.001 tầng gọi, vượt quá giới hạn độ sâu đệ quy mặc định của Python (1.000 tầng theo sys.getrecursionlimit()) và bị dừng đột ngột với lỗi RecursionError: maximum recursion depth exceeded. Với quy mô từ 1.000 hộ trở lên cần chuyển hai hàm này sang dùng vòng lặp thay cho đệ quy.