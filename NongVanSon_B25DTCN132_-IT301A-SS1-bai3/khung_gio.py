"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""

def parse_hour(text):
    """Trả về giờ từ chuỗi HH:MM; chuỗi không hợp lệ thì trả về None."""
    if not isinstance(text, str):
        return None
    text = text.strip()
    if len(text) != 5 or text[2] != ":":
        return None
    if not ("0" <= text[0] <= "9" and "0" <= text[1] <= "9" and "0" <= text[3] <= "9" and "0" <= text[4] <= "9"):
        return None
    hour = int(text[:2])
    minute = int(text[3:])
    if hour > 23 or minute > 59:
        return None
    return hour

def count_by_hour(times):
    """Trả về (24 ô đếm theo giờ, số dòng không hợp lệ)."""
    counts = [0] * 24
    invalid = 0
    # Duyệt mỗi dòng đúng một lần; bộ đếm luôn có 24 phần tử nên bộ nhớ O(1).
    for time_text in times:
        hour = parse_hour(time_text)
        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1
    return counts, invalid

def peak_hour_message(times):
    """Trả về thông báo về khung giờ có nhiều đơn nhất."""
    counts, invalid = count_by_hour(times)
    peak_hour = -1
    peak_count = 0
    # Duyệt tăng dần và chỉ cập nhật khi lớn hơn để giữ giờ sớm hơn nếu hòa.
    for hour in range(24):
        if counts[hour] > peak_count:
            peak_hour = hour
            peak_count = counts[hour]
    if peak_hour == -1:
        return "Chưa có đơn hàng hợp lệ. Bỏ qua " + str(invalid) + " dòng lỗi."
    hour_text = str(peak_hour).zfill(2)
    return "Giờ cao điểm: " + hour_text + ":00 - " + hour_text + ":59 (" + str(peak_count) + " đơn). Bỏ qua " + str(invalid) + " dòng lỗi."

if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print('parse_hour(" 09:05 "):', parse_hour(" 09:05 "), '| parse_hour("24:10"):', parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))
