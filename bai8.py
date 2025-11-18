a = int(input("nhập số nguyên a: "))
b = int(input("nhập số nguyên b: "))
c = int(input("nhập số nguyên c: "))


if a+b>c and a+c>b and b+c>a:
    print(f"{a}, {b}, {c} là 3 cạnh của 1 tam giác")
else:
    print(f"{a}, {b}, {c} không phải cạnh của tam giác")