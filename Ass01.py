num1 = int(input("Enter the number : "))
num2 = int(input("Enter the number : "))
num3 = int(input("Enter the number : "))
if(num1<=num2 and num1<=num3):
    print(f"The samllest number is {num1}")
elif(num2<=num1 and num2<=num3):
    print(f"The samllest number is {num2}")
elif(num3<=num1 and num3<=num2):
    print(f"The smallest number is {num3}")

