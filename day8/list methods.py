num = [1,2,3,4,5,6,4]
num.append(30) #Inserts at the end of the list
num.insert(0, 67) #Inserts at whatever index you right on the index (index_value, value)
num.remove(4) #remove a specific number, not the index
#num.clear() #Clears the array
num.pop() #removes the end of the list
print(num)
print(num.index(5)) #print the specific index value
print(num.count(4)) #prints the total amount of a specific value in a list
num.sort() #Sorts the list in ascending order
print(num)

num2 = num.copy() #Copies a list
num2.reverse() #Sorts the list in descending order
print(num2)