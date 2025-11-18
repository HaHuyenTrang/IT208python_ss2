number = int(input("nhập vào 1 số nguyên: "))
if number %3 == 0:
    print(f"số vừa nhập chia hết cho 3: {number}")
elif number %5 == 0:
    print(f"số vừa nhập chia hết cho 5: {number}")
elif number %3 == 0 and number %5 == 0:
    print(f"số vừa nhập chia hết cho 3 và 5: {number}")
else:
    print(f"số vừa nhập không chia hết cho 3 và 5: {number}")
    
    