#ABSTRACT CLASS- need to be subclassed,(child should inherit
#  everything(everyfunction)from parent class. abc-abstract base class)

from abc import ABC, abstractmethod 

class vehicle(ABC):

    @abstractmethod
    def go(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class car(vehicle):
    def go(self):
        print ('The car can go')

    def stop(self):
        print('the car can stop')

class boat(vehicle):
    def go(self):
        print('The baot can soar')
    
    def stop(self):
        print('The boat can stop')

bat = boat()      
car1 = car()
car1.go()
bat.go()