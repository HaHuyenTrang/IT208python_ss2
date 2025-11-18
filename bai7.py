a = int(input("nhập số nguyên a: "))
b = int(input("nhập số nguyên b: "))

for y in range(a, b+1):
    if y > 1: # số nguyên tố phải > 1
        prime = True
        for i in range(2, y):
            #kiểm tra các ước từ 2 đến √y:
            #Nếu y % i == 0 → không phải số nguyên tố.
            if y % i == 0:
                prime = False
                break
        if prime:
            print(y, end=" ")
        
