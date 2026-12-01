# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| parse_hour(text) | Một chuỗi thời điểm str dạng HH:MM. | Trả về giờ dạng số nguyên từ 0 đến 23. Ví dụ 20:15 trả về 20. | Xóa khoảng trắng hai đầu. Chuỗi sai độ dài, sai dấu hai chấm, không đủ chữ số, giờ ngoài 00–23 hoặc phút ngoài 00–59 đều trả về None. |
| count_by_hour(times) | Danh sách hoặc dữ liệu có thể duyệt gồm các chuỗi thời điểm. | Trả về tuple (counts, invalid); counts là list đúng 24 số nguyên, counts[h] là số đơn trong giờ h; invalid là số dòng lỗi. | Dòng lỗi như 24:10, 07:60, 9:05 được bỏ qua và tăng invalid. Chuỗi có khoảng trắng hai đầu vẫn được tính. Danh sách rỗng trả về 24 số 0 và 0 dòng lỗi. |
| peak_hour_message(times) | Danh sách hoặc dữ liệu có thể duyệt gồm các chuỗi thời điểm. | Trả về chuỗi thông báo gồm giờ cao điểm, số đơn và số dòng lỗi. | Nếu nhiều giờ có cùng số đơn cao nhất thì chọn giờ nhỏ hơn. Giờ 0 và giờ 8 hiển thị đủ hai chữ số. Nếu không có đơn hợp lệ thì trả về thông báo chưa có đơn hàng hợp lệ, kèm số dòng lỗi. |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

Trong một ngày chỉ có 24 giá trị giờ, từ 0 đến 23. Ta không cần giữ lại thời điểm của từng đơn mà chỉ cần tăng ô đếm tương ứng khi đọc được giờ hợp lệ. Vì vậy, dù có hàng trăm nghìn đơn thì danh sách đếm vẫn luôn chỉ có 24 phần tử.

Với dữ liệu chạy thử trong khung_gio.py, các ô khác 0 là:

| Giờ | Số đơn |
|---:|---:|
| 9 | 1 |
| 13 | 2 |
| 20 | 3 |
| 21 | 2 |

Có 3 dòng lỗi: "24:10", "07:60" và "9:05". Giờ 20 có 3 đơn nên là giờ cao điểm.

## 3. Các bước kiểm tra trong parse_hour

1. Kiểm tra đầu vào có phải chuỗi không; nếu không thì trả về None.
2. Dùng strip() để bỏ khoảng trắng ở hai đầu.
3. Kiểm tra độ dài đúng 5 ký tự.
4. Kiểm tra ký tự ở vị trí thứ ba (chỉ số 2) là dấu hai chấm.
5. Kiểm tra bốn vị trí còn lại đều là chữ số.
6. Khi định dạng đã đúng, chuyển phần giờ và phút sang số nguyên bằng int().
7. Kiểm tra giờ nằm trong 0–23 và phút nằm trong 0–59. Nếu đúng thì trả về giờ, nếu sai thì trả về None.

Phải kiểm tra độ dài và dấu hai chấm trước khi gọi int() để tránh chuyển đổi một chuỗi sai định dạng, thiếu ký tự hoặc có dấu phân cách sai. Kiểm tra chữ số trước khi chuyển đổi giúp hàm không bị dừng vì lỗi chuyển chuỗi thành số.

## 4. Mã giả của peak_hour_message

    Nhận danh sách times
    counts, invalid = count_by_hour(times)
    peak_hour = -1
    peak_count = 0
    Duyệt hour từ 0 đến 23:
        Nếu counts[hour] > peak_count:
            peak_count = counts[hour]
            peak_hour = hour
    Nếu peak_hour vẫn bằng -1:
        Trả về thông báo chưa có đơn hợp lệ và số dòng lỗi
    Trả về thông báo peak_hour, peak_count và số dòng lỗi

Điểm quyết định việc chọn giờ sớm hơn là duyệt giờ theo thứ tự tăng dần từ 0 đến 23 và dùng điều kiện >, không dùng >=. Khi hai giờ bằng số đơn, giờ sau không thay thế giờ đã chọn trước đó.

## 5. Độ phức tạp

Gọi n là số dòng thời điểm đầu vào.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| parse_hour(text) | O(1), vì chuỗi thời điểm có độ dài cố định 5 ký tự sau khi bỏ khoảng trắng. | O(1) |
| count_by_hour(times) | O(n), mỗi dòng được duyệt và xử lý một lần. | O(1), luôn dùng đúng 24 ô đếm, không phụ thuộc n. |
| peak_hour_message(times) | O(n), đếm n dòng rồi duyệt thêm đúng 24 ô. | O(1), ngoài 24 ô đếm chỉ có một số biến đếm. |

Nếu lưu tất cả giờ vào một list rồi sắp xếp, thời gian thường là O(n log n) và bộ nhớ phụ là O(n) vì phải lưu từng dòng hợp lệ. Cách 24 ô đếm chỉ cần O(n) thời gian và O(1) bộ nhớ phụ. Cách đếm cũng không cần sắp xếp vì chỉ cần so sánh 24 số đếm.

## 6. Thêm khung giờ vắng nhất

Có thể bổ sung một lượt duyệt 24 ô sau khi đếm. Bỏ qua các ô có giá trị 0, sau đó tìm giá trị nhỏ nhất trong các ô còn lại. Nếu muốn khi bằng nhau chọn giờ sớm hơn thì duyệt từ 0 đến 23 và chỉ cập nhật khi số đếm nhỏ hơn giá trị nhỏ nhất hiện tại.

Không cần lưu thêm từng đơn hoặc thêm cấu trúc dữ liệu theo n. Thời gian vẫn là O(n) vì chỉ thêm tối đa 24 bước duyệt; bộ nhớ phụ vẫn là O(1).
