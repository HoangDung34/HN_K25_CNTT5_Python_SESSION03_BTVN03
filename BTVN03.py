'''
1. Phân tích và thiết kế giải pháp
    1.1. Phân tích Input/Output
        input: Họ và tên bệnh nhân (str), Tuổi của bệnh nhân (Kiểu số nguyên)
        output: Tên (str), Tuổi(int) và Kết quả phân luồng
    1.2. Đề xuất giải pháp
        sử dụng: if - elif - else, toán tử logic or
            dùng .strip(): kiểm tra rỗng
            dùng if - else - if: phân luồng
            dùng toán tử or để kiểm tra tuổi
    1.3. Thiết kế Pseudocode 
        nhập tên, tuổi
        kiểm tra chuỗi rỗng và khoảng trắng hoặc tuối < 0 hoặc tuổi > 150
            báo lỗi kết thúc chương trình
        kiểm tra phân luồng
            nếu tuổi < 6
                in ra "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
            nếu >= 80
                in ra "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
            còn lại:
                khám thường
        in phiếu khám kết thúc chương trình
'''
# 2.Triển khai code
name = input("Nhập tên bệnh nhân: ")
age = int(input("Nhập tuổi bệnh nhân: "))

# kiểm tra lỗi
if name.strip() == "":
    print("Tên bệnh nhân không được để trống!!!")
elif age < 0 or age > 150:
    print("LỖI: Tuổi không hợp lệ (0-150)!")

# phân luồng
else:
    if age < 6:
        classify = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    elif age >= 80:
        classify = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    else:
        classify = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

    #in phiếu khám
    print("--- phiếu khám ---")
    print(f"Tên: {name}")
    print(f"Tuổi: {age}")
    print(f"kết quả phân luồng: {classify}")



