command = ""
started = False
fuel = 100


while command != "quit":
     command = input(">").lower()
     if command == "help":
         print("Start - Start your Engine")
         print ("Stop - Stop your Engine")
         print("Refuel - Fill up your Gas Tank!")
         print("Leave - quit the game")
     elif command == "start":
         if started:
             print("Car is Already Started")
         elif fuel <= 0:
             print("No Fuel!")
         else:
             started = True
             fuel = fuel - 10
             print("Moving your car")
             print("Fuel Amount:", fuel)
     elif command == "stop":
         if started:
             started = False
             print("Stopping car")
         else:
            print("Car is Already Stopped")
     elif command == "refuel":
         if fuel >= 1:
             print("Cannot Refuel! Gas tank is not Empty!")
         else:
            fuel += 100
            print("You have succesfully Refueled")
            print("Fuel Amount:", fuel)
         
     elif command == "quit":
         print("You have Quit")
         break
     else:
         print("Sorry I dont udnerstand!")