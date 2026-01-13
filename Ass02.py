num = int(input("Enter the number : "))
if(num>0):
    if(num in range(0,10)):
        print(f"The given number {num} is single digit ")
    elif(num in range(10,100)):
        print(f"The given number {num} is double  digit ")
        
    elif(num in range(100,1000)):
        print(f"The given number {num} is triple  digit ")
    else:
        print(f"The given number {num} has more than 3 digits  ")
elif(num==0):
    print("The number is neither negative nor positive it is neutral number and it is zero")
else:
    print("The given number is negative ")
    
        
        