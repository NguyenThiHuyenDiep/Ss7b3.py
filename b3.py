raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

choice = ""

while choice != "4":
    print("""
===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa dữ liệu và in báo cáo
3. Tìm kiếm nhân viên theo mã ID
4. Thoát chương trình
""")

    choice = input("Chọn chức năng: ").strip()

    if choice == "1":

        print("\nDỮ LIỆU GỐC:")
        print(raw_data)

    elif choice == "2":
        print("\n===== BÁO CÁO NHÂN SỰ =====")

        employees = raw_data.split("|")

        for employee in employees:
            info = employee.split(";")
            emp_id = info[0].strip().upper()
            name = info[1].strip().title()
            phone = info[2].strip()
            department = info[3].strip().upper()

            phone = phone.replace("-", "")

            if phone.isdigit():
                phone = "******" + phone[-4:]
            else:
                phone = "Invalid Format"

            print("ID:", emp_id)
            print("Tên:", name)
            print("SĐT:", phone)
            print("Phòng ban:", department)
            print("-" * 30)

    elif choice == "3":

        search_id = input(
            "Nhập mã nhân viên: "
        ).strip().upper()

        employees = raw_data.split("|")

        found = False

        for employee in employees:

            info = employee.split(";")
            emp_id = info[0].strip().upper()
            name = info[1].strip().title()
            phone = info[2].strip().replace("-", "")
            department = info[3].strip().upper()

            if phone.isdigit():
                phone = "******" + phone[-4:]
            else:
                phone = "Invalid Format"

            if search_id == emp_id:

                print("\nĐÃ TÌM THẤY")
                print("ID:", emp_id)
                print("Tên:", name)
                print("SĐT:", phone)
                print("Phòng ban:", department)

                found = True
                break

        if found == False:
            print("Không tìm thấy nhân viên")

    elif choice == "4":
        print("Thoát chương trình")

    else:
        print('Lựa chọn không hợp lệ, vui lòng nhập lại!')
