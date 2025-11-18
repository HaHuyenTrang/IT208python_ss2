n = int(input("nhập vào số nguyên dương n: "))
num = 1

for i in range(1,n+1):
    num *= i
    
print(f"{n}! = {num}")