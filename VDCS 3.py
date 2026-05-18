# Input
# Họ và tên bệnh nhân: str
# Tuổi bệnh nhân: int

# Output:
# Trường hợp hợp lệ

# Hệ thống in Phiếu khám bệnh điện tử:

# Tên bệnh nhân: Nguyễn Văn A
# Tuổi: 5
# Kết quả phân luồng:
# ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.

# Trường hợp dữ liệu lỗi

# Hệ thống chỉ in cảnh báo:
# LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi(0-150)!
# và kết thúc chương trình.

# Đề xuất giải pháp:
# Hệ thống cần xử lý theo 2 giai đoạn: Giai đoạn 1 — Kiểm tra lỗi dữ liệu

# Dùng:
# if
# toán tử logic or
# hàm strip()

# Để phát hiện: Lỗi tên
# patient_name.strip() == ""
# => loại bỏ khoảng trắng đầu/cuối
# nếu kết quả rỗng -> tên không hợp lệ
# Lỗi tuổi: patient_age < 0 or patient_age > 150

# Giai đoạn 2 — Phân luồng bệnh nhân
# Dùng: if - elif - else

# Nhập tên bệnh nhân
# Nhập tuổi bệnh nhân

# Kiểm tra dữ liệu:

# Nếu tên rỗng hoặc chỉ chứa khoảng trắng
#     In lỗi
#     Kết thúc chương trình

# Nếu tuổi < 0 hoặc tuổi > 150
#     In lỗi
#     Kết thúc chương trình

# Phân luồng bệnh nhân:

# Nếu tuổi < 6
#     Ưu tiên bệnh nhi

# Ngược lại nếu tuổi >= 80
#     Ưu tiên người cao tuổi

# Ngược lại
#     Khám thường

# In phiếu khám bệnh điện tử

patient_name = input("Nhập họ và tên bệnh nhân (Ví dụ: Nguyễn Văn A): ")

patient_age = int(input("Nhập tuổi bệnh nhân (Ví dụ: 25): "))

if patient_name == "":
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi(0-150)!")
elif patient_age < 0 or patient_age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi(0-150)!")
else:
    if patient_age < 6:
        result = ("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.")
    elif patient_age >= 80:
        result = ("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")
    else:
        result = ("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")


    print("\n===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")
    print("Tên bệnh nhân:", patient_name)
    print("Tuổi:", patient_age)
    print("\nKết quả phân luồng:")
    print(result)