print("===== HỆ THỐNG TIẾP NHẬN SINH HIỆU =====")

ma_benh_nhan = input("Nhập mã bệnh nhân: ")

nhiet_do_str = input("Nhập nhiệt độ cơ thể: ")
nhiet_do = float(nhiet_do_str)

nhip_tim_str = input("Nhập nhịp tim: ")
nhip_tim = int(nhip_tim_str)

print("\n===== THÔNG TIN BỆNH NHÂN =====")

print("Mã bệnh nhân:", ma_benh_nhan)
print("Nhiệt độ cơ thể:", nhiet_do)
print("Nhịp tim:", nhip_tim)

print("\n===== KIỂM TRA KIỂU DỮ LIỆU =====")

print(type(nhiet_do))
print(type(nhip_tim))