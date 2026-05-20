print("---THÔNG TIN BỆNH NHÂN---")

name = input("Họ và tên bệnh nhân: ").strip()
age = int(input("Tuổi của bệnh nhân: "))

# Điều kiện lồng
if name == "":
    print("LỖI: Tên không được để trống!")
else:
    if age <= 0 or age >= 150:
        print("LỖI: Tuổi nằm ngoài phạm vi con người (0-150)!")
    else:
        if age <= 6:
            result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
        else:
            if age >= 80:
                result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
            else:
                result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

        print("---PHIẾU KHÁM BỆNH ĐIỆN TỬ---")
        print(f"Tên: {name} - Tuổi: {age} - Kết quả phân luồng: {result}")