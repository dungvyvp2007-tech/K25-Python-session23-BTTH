from tabulate import tabulate

def display_records(attendance_book):
    """
    Chức năng 1: Sử dụng tabulate để in bảng chấm công đẹp mắt.
    """
    print("\n" + "="*20 + " BẢNG CHẤM CÔNG NGÀY " + "="*20)
    
    # Định dạng lại dữ liệu trước khi nạp vào bảng tabulate
    table_data = []
    for emp in attendance_book:
        clock_in = emp["times"][0]
        clock_out = emp["times"][1] if emp["times"][1] is not None else "[Đang làm việc]"
        
        table_data.append([emp["id"], emp["name"], clock_in, clock_out])
        
    headers = ["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"]
    
    # Render bảng dạng grid của tabulate
    print(tabulate(table_data, headers=headers, tablefmt="grid", stralign="left"))
    print("=" * 61)