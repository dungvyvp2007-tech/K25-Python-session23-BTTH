from datetime import datetime as dt

def evaluate_flex_time(attendance_book):
    """
    Chức năng 4: Đánh giá vi phạm dựa trên luật Flex-time của Rikkei
    """
    print("\n" + "-"*15 + " KẾT QUẢ ĐÁNH GIÁ VI PHẠM (FLEX-TIME) " + "-"*15)
    
    time_format = "%H:%M"
    limit_time = dt.strptime("10:00", time_format) # Giới hạn muộn tối đa 90p
    
    for emp in attendance_book:
        clock_in_str, clock_out_str = emp["times"]
        
        # Nếu chưa chấm công ra, bỏ qua không đánh giá vi phạm thời gian làm việc
        if clock_out_str is None:
            print(f" {emp['id']} - {emp['name']}: Đang làm việc (Chưa chấm công ra).")
            continue
            
        # Ép kiểu chuỗi sang đối tượng datetime để tính toán
        in_time = dt.strptime(clock_in_str, time_format)
        out_time = dt.strptime(clock_out_str, time_format)
        
        # 1. Kiểm tra luật đi muộn quá 90 phút (sau 10:00)
        if in_time > limit_time:
            print(f"🔴 {emp['id']} - {emp['name']}: Vi phạm: Đến muộn quá 90 phút ({clock_in_str}).")
            continue
            
        # 2. Tính toán tổng thời gian làm việc (Giờ Ra - Giờ Vào)
        work_duration = out_time - in_time
        total_seconds = work_duration.total_seconds()
        required_seconds = 9 * 3600 # 9 tiếng đổi ra giây (bao gồm cả nghỉ trưa)
        
        # Kiểm tra điều kiện làm bù đủ 9 tiếng
        if total_seconds < required_seconds:
            print(f"🟡 {emp['id']} - {emp['name']}: Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
        else:
            print(f"🟢 {emp['id']} - {emp['name']}: Hợp lệ: Hoàn thành ca làm việc.")
            
    print("-" * 68)