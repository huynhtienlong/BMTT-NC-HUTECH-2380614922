# Nhập số từ người dùng 
so = int(input("Nhập một So nguyên: ")) 
# Kiếm tra xem số đó có phái Số chăn hay không 
if so % 2 == 0:
   print (so, "là số chần.")
else:
    print(so, "không phải là số chẵn.")