# Nhập tổng số tiền hóa đơn
tong_tien = int(input("Nhập tổng số tiền hóa đơn: "))

# Tính giảm giá
if tong_tien >= 500000:
    giam_gia = tong_tien * 0.10
else:
    giam_gia = 0

# Tính số tiền phải trả
thanh_toan = tong_tien - giam_gia

# In kết quả
print("Số tiền giảm giá:", int(giam_gia), "VND")
print("Số tiền khách phải trả:", int(thanh_toan), "VND")