  #INHERITANCE 

class Animal:
    def __init__(self,name,color):
        self.name = name
        self.color = color

    def eat(self):
        print(f"{self.name} can eat" )

    def sleep(self):
        print(f"{self.name} can sleep")

class german(Animal):
    def breed(self):
        print(f'{self.name} is german')

class shepard(Animal):
    def breed(self):
     print(f'{self.name} is shepard')

class tommy(german,shepard):
    pass

class tiger(shepard):
    pass

tommy1 = tommy('Amaan','brown')
tiger1 = tiger('anam','white')
tommy1.breed()
tiger1.breed()
tiger1.sleep()