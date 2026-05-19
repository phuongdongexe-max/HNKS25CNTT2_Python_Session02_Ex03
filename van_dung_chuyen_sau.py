name = input("Nhập họ và tên bệnh nhân: ")
age = int(input("Nhập tuổi của bệnh nhân: "))

if name.strip() == "" or age < 0 or age > 150: # strip() để loại bỏ khoảng trắng bị thừa khi người dùng nhập liệu từ bàn phím
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    exit() # Thoát chương trình ngay

# Phân loại bệnh nhân theo từng mốc tuổi khác nhau
if age < 6:
    triage = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
elif age >= 80:
    triage = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
else:
    triage = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."
    
# In ra màn hình thông tin đầy đủ
print("\n--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---")
print("Họ và tên bệnh nhân:", name.strip())
print("Tuổi bệnh nhân     :", age)
print("Kết quả phân luồng :", triage)