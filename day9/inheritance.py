class Human:
    def __init__(self, name):
        self.name = name
        
    def walk(self):
        print(f"{self.name} is Walking")


class Monkey(Human):   #Inherited the Human Class
    pass
        
        
class Fish:
    def print(self):
        print("Swim")
        

rjhay = Human("Rjhay")
charles = Monkey("Charles")

rjhay.walk()
charles.walk()
