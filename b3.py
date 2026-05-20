for employee_number in range(1, 4):
    print(f"\n--- Nhập thông tin nhân viên thứ {employee_number} ---")

    employee_id = input("Nhập mã nhân viên: ")
    full_name = input("Nhập họ và tên: ")
    department = input("Nhập phòng ban: ")

    if employee_id.strip() == "" or full_name.strip() == "":
        print("\n[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue

    print("\nHồ sơ nhân sự")
    print(f"Mã nhân viên: {employee_id}")
    print(f"Họ và tên: {full_name}")
    print(f"Phòng ban: {department}")
