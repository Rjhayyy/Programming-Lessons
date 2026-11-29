names = ["Brim","Jett","Chamber","Sova","Reyna"]
names[0] = "Viper" #Changes the list based on the index inserted
print(names)



num = [1,2,3,4,5] #The array of numbers
highest = num[0]  #Assign the start of the list to highest

for x in num: #loop through every index in num
    if x > highest: #if x is greater than the highest
     highest = x    # we will set the highest to the current iteration
print(highest)            #we will print x once x is greater than the highest which is the 5th iteration