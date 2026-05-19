full_name = input("Nhập vào họ và tên của bạn: ").strip()
raw_age = input("Nhập tuổi: ").strip()

if full_name == "" or raw_age == "" or raw_age < 0 or raw_age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
elif raw_age < 6:
    print("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.")
elif 6 <= raw_age < 80:
    print("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")
else: 
    print("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")







# - input:
#     + tên (str)
#     + tuổi (str)
# - output:
#     + thông báo

# - cần dùng hàm strip() để ktra liệu có nhập rác k
