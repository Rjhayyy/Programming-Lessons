class Person:
    def __init__(self, name, age, location):
        self.name = name
        self.age = age
        self.location = location
        print(name)
    
    def talk(self):
        print("bla bla bla")
        print(f"I am from {self.location}")    
    
        
rjhay = Person("Rjhay", 22, "Antipolo")

print(rjhay.name)
rjhay.talk()