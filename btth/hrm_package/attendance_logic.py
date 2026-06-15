def clock_in(attendance_book, emp_id, name, check_in_time):
    """
    Chức năng 2: Chấm công vào (Mã NV không được trùng)
    """
    # Kiểm tra trùng ID
    for emp in attendance_book:
        if emp["id"] == emp_id:
            return False, f"Lỗi: Mã nhân viên '{emp_id}' đã tồn tại trong hệ thống!"
            
    # Tạo mới bản ghi với tuple (Giờ vào, None)
    new_record = {
        "id": emp_id,
        "name": name,
        "times": (check_in_time, None)
    }
    attendance_book.append(new_record)
    return True, f"Thành công: Đã ghi nhận {emp_id} chấm công vào lúc {check_in_time}!"

def clock_out(attendance_book, emp_id, check_out_time):
    """
    Chức năng 3: Chấm công ra bằng cách trích xuất và ghi đè Tuple cũ
    """
    for emp in attendance_book:
        if emp["id"] == emp_id:
            # Xử lý Tuple cốt lõi: Trích xuất giờ vào cũ
            old_clock_in = emp["times"][0]
            
            # Tạo Tuple hoàn toàn mới kết hợp (Giờ Vào cũ, Giờ Ra mới) và ghi đè
            emp["times"] = (old_clock_in, check_out_time)
            return True, f"Thành công: Đã ghi nhận {emp_id} chấm công ra lúc {check_out_time}!"
            
    return False, f"Lỗi: Không tìm thấy nhân viên có mã '{emp_id}'."