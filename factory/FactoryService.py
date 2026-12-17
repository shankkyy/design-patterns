from Factory import Factory 
from Car import Car
from Bike import Bike
from Truck import Truck
class FactoryService:
     def prepare_vehicle(self,vehicle_type):
          if vehicle_type.lower()=="car":
           return Factory.create_object(Car)
          elif vehicle_type.lower()=="bike":
           return Factory.create_object(Bike)
          else:
           return Factory.create_object(Truck)