so_gio_lam = float (input ("Nhập Sơ giò làm mỗi tuần: ")) 
luong_gio = float (input("Nhập thù lão trên mỗi giò làm tiêu chuẩn: "))
gio_tieu_chuan = 44 # So giờ Lam chuẩn mỗi tuần 
gio_vuot_chuan = max(0, so_gio_lam - gio_tieu_chuan) #So giờ Lam vuot chuẩn mỗi tuần 
thuc_linh = gio_tieu_chuan * luong_gio + gio_vuot_chuan * luong_gio * 1.5
# Tinh tong thu nhap
print(f"So tiênm của nhân viên : {thuc_linh}")

