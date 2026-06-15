# Sử dụng cú pháp import nâng cao tránh xung đột không gian tên (namespace)
from hrm_package.ui_display import display_records as show_table
from hrm_package.attendance_logic import clock_in as check_in, clock_out as check_out
from hrm_package.time_calc import evaluate_flex_time as analyze_records

def main():
    # Dữ liệu khởi tạo mẫu (Mock Data)
    attendance_book = [
        {"id": "NV01", "name": "Nguyễn Văn A", "times": ("08:30", "17:30")},
        {"id": "NV02", "name": "Trần Thị B", "times": ("09:30", None)},
        {"id": "NV03", "name": "Lê Văn C", "times": ("10:15", "19:15")}
    ]
    
    while True:
        print("\n=== HỆ THỐNG CHẤM CÔNG RIKKEI (FLEX-TIME) ===")
        print("1. Xem bảng chấm công ngày")
        print("2. Chấm công Vào (Clock-in)")
        print("3. Chấm công Ra (Clock-out)")
        print("4. Đánh giá vi phạm")
        print("5. Thoát chương trình")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            show_table(attendance_book)
            
        elif choice == "2":
            print("\n--- CHẤM CÔNG VÀO ---")
            emp_id = input("Nhập mã nhân viên: ").strip().upper()
            name = input("Nhập tên nhân viên: ").strip()
            check_in_time = input("Nhập giờ vào (HH:MM): ").strip()
            
            success, msg = check_in(attendance_book, emp_id, name, check_in_time)
            print(msg)
            
        elif choice == "3":
            print("\n--- CHẤM CÔNG RA ---")
            emp_id = input("Nhập mã nhân viên: ").strip().upper()
            check_out_time = input("Nhập giờ ra (HH:MM): ").strip()
            
            success, msg = check_out(attendance_book, emp_id, check_out_time)
            print(msg)
            
        elif choice == "4":
            analyze_records(attendance_book)
            
        elif choice == "5":
            print("\n Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("⚠️ Lựa chọn không hợp lệ! Vui lòng nhập lại từ 1 đến 5.")

if __name__ == "__main__":
    main()