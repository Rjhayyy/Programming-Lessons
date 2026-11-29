guess_num = 5  
guess_count = 0
guess_amount = 3

while guess_count < guess_amount:
    answer = int(input("Guess: "))
    guess_count += 1                #Tells the while loop the amount of guess used
    if answer == guess_num:         #Validates the answer if its correct
        print("Congrats you Guessed Correctly!")
        break                       #break ends the while loop if it doesnt reach the maximum count
else:                               #Else of While loop if maximum guess has been reached
    print("Nice Try! 3 attempt reached")   
    
    