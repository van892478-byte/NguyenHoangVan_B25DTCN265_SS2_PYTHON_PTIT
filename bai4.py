n = int(input("Nhập vào một số nguyên dương n: "))
so_ban_dau = n
so_dao_nguoc = 0

while n > 0:
    chu_so_cuoi = n % 10
    so_dao_nguoc = (so_dao_nguoc * 10) + chu_so_cuoi
    n = n // 10

if so_ban_dau == so_dao_nguoc:
    print("Số vừa nhập là số đối xứng.")
else:
    print("Số vừa nhập không phải là số đối xứng.")