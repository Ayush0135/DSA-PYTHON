n = 5873
num = n
count = 0
while n > 0:
    last_digit = num%10 
    count+=1
    # type: ignore
    print(last_digit)
    num=n//10
print("Total number of digits in the number is: ", count)