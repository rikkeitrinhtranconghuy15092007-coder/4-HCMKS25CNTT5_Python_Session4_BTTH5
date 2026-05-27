print("=== TỔNG KẾT DOANH THU CA ===\n")

tong_doanh_thu = 0
so_hoa_don = 0
so_hoa_don_lon = 0
khach_hang = 1
tiep_tuc = 'C'

print("Nhập thông tin hóa đơn cho ca làm việc (nhập K để kết thúc)\n")

while tiep_tuc == 'C':
    hop_le = False
    while not hop_le:
        try:
            gia_tri = int(input(f"Khách hàng {khach_hang} - Nhập giá trị hóa đơn: "))
            hop_le = True
        except ValueError:
            print("Giá trị không hợp lệ. Vui lòng nhập lại số nguyên.")
    
    tong_doanh_thu += gia_tri
    so_hoa_don += 1
    if gia_tri >= 1000000:
        so_hoa_don_lon += 1
    
    hop_le = False
    while not hop_le:
        lua_chon = input("Có muốn nhập tiếp hóa đơn không? (C/K): ").strip().upper()
        if lua_chon in ['C', 'K']:
            tiep_tuc = lua_chon
            hop_le = True
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập C hoặc K.")
    
    khach_hang += 1

print("\n" + "-" * 60)
print("   BÁO CÁO TỔNG KẾT DOANH THU CA")
print("-" * 60)

if so_hoa_don == 0:
    print("Không có hóa đơn nào được nhập trong ca làm việc.")
else:
    ty_le = (so_hoa_don_lon / so_hoa_don) * 100
    print(f"Tổng số hóa đơn đã xử lý     : {so_hoa_don} hóa đơn")
    print(f"Tổng doanh thu ca làm việc    : {tong_doanh_thu:>15,} VNĐ")
    print(f"Số hóa đơn lớn (>= 1.000.000) : {so_hoa_don_lon} hóa đơn")
    print(f"Tỷ lệ hóa đơn lớn             : {ty_le:.2f}%")

print("-" * 60)