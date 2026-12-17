from FactoryService import FactoryService
from Car import Car
from Bike import Bike
from Truck import Truck


factory_service=FactoryService()

vehicle= factory_service.prepare_vehicle("Car")
vehicle.spec_vehicle()



