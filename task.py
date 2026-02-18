num = int(input("Enter your value of n: "))
strong_num = 0
for number in str(num):
    number = int(number)

    factorial = 1
    for i in range(1, number+1):
        factorial *= i
        
    strong_num += factorial

if strong_num == num:
    print("Strong Number")
else:
    print("Not a strong number")