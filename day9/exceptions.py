try:
    age = int(input("How old Are you?"))
except ValueError:
    print("Invalid Value!")
    
    
    
while True:
    num = int(input("Enter Number: "))
    if num == 0:
        break
    
    print(num)