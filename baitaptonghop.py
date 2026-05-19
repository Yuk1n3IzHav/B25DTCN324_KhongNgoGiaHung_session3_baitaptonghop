
continue_program = "y"

while continue_program == "y":
    employee_count = int(input("Nhập số lượng nhân viên: "))

    for i in range(employee_count):

        print(f"\nNhân viên thứ {i + 1}")

        employee_name = input("Tên nhân viên: ")

        working_days = int(input("Số ngày đi làm: "))

        print("\nThông tin nhân viên:")
        print("Tên nhân viên:", employee_name)
        print("Số ngày đi làm:", working_days)

        if working_days < 20:
            print("Đánh giá: Cần cải thiện chuyên cần")
        else:
            print("Đánh giá: Nhân viên chuyên cần tốt")

    continue_program = input(
        "Tiếp tục chương trình? (y/n): "
    )

print("Chương trình kết thúc")