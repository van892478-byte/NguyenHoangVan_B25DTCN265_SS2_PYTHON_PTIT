a = int(input("Nhập số a: "))
b = int(input("Nhập số b: "))

print("Các số nguyên tố trong khoảng từ", a, "đến", b, "là:")

for n in range(a, b + 1):
    if n > 1:
        is_prime = True
        for i in range(2, n):
            if n % i == 0:
                is_prime = False
                break
        if is_prime:
            print(n)