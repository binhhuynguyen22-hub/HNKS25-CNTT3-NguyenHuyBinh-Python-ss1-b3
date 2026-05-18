#phân tích hướng làm
#input 
# họ và tên bệnh nhân dùng str
# mã bệnh án dùng str 
# khoa và phòng khám dùng str 

# output : Bệnh nhân: Nguyễn Văn An - Mã BA: BN1024 - Chuyển tới: Khoa Nội

# Đề xuất giải pháp
# Hướng xử lý bài toán

# Hiển thị giao diện tiêu đề hệ thống
# Nhập thông tin bệnh nhân bằng hàm input()
# Lưu dữ liệu vào các biến
# Tổng hợp thông tin
# In Phiếu khám bệnh điện tử theo đúng yêu cầu

# các hàm sử dụng: input và print

# bắt đầu trương trình
# nhập họ tên bệnh nhân và lưu vào biến patient_name

# nhập mã bênh án lưu vào medical_id

# nhập phòng khám lưu vào department 

# hiển thị "Bệnh nhân: [Tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa/phòng khám]"

# kết thúc chương trình
patient_name = input ("Nhập họ tên bệnh nhân : ") 
medical_id = input ("Nhập mã bệnh án : ")
department = input ("Nhập khoa/phòng khám : ")
print (f"Bệnh nhân: {patient_name} - Mã BA: {medical_id} - Chuyển tới: {department}")

#hiển thị phiếu khám bệnh
print (" --- PHIẾU KHÁM BỆNH ĐIỆN TỬ --- ")
print (f"Bệnh nhân: {patient_name} - Mã BA: {medical_id} - Chuyển tới: {department}")
