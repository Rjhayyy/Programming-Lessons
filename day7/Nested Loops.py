num = [5,2,5,2,2]

for x in num: #Counts how many stars to print
    print()   #Makes the space when the stars are counted
    for y in range(x): #Nested loop to convert the int x to stars
      print("*",end="") #Print * depending on integer count end="" tells it to print at the end of the print on initial for loop not below it

