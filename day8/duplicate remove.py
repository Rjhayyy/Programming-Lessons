list = [1,5,2,3,4,1,5,6,4,7]

unique = [] #Insert the unique numbers here

for x in list:  #Iterate through the list
    if x not in unique: #if the list is not in unique list, if already in unique, move to next num
        unique.append(x) #add it
print(unique) #once loop ends, print unique with the stored valu