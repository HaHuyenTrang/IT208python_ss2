number = int(input("nhập số nguyên dương: "))
temp = number

#temp = num
#Lưu lại số gốc để lát so sánh.

rev = 0

while temp > 0:
    digit = temp % 10
    rev = rev * 10 +digit
    temp //= 10 # bỏ số cuối sau khi tìm được digit
    
if rev == number:
    print(f"{number} là số đối xứng")
else:
    print(f"{number} không phải số đối xứng")