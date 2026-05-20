#Tạo một danh sách rồng để lưu kết quả 
j = []
# Duyệt qua tất cá Các số tronB đoạn từ 2000 đến 3200 kiểm tra xem số i có chia hết cho 7 va không phải là bội Số cúa u không O 
for i in range(2000, 3201):
     if (i % 7 == 0) and (i % 5 != 0):
         j.append(str(i))
print (','.join(j))