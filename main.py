number = int(input("Enter in a number either an armstrong number or not:"))

result=0
temp=number
while temp>0:
    digit = temp % 10
    result += digit ** 3
    temp //= 10
    
    print(result)
    if number == result:
        print("Armstrong number")
    else:
        print("Not an armstrong number")