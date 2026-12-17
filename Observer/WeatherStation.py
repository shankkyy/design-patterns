

from observer import Observer
from typing import List

class WeatherStation:
      def __init__(self):
          self.__temperature=0
          self.observers:List[Observer]=[]
        
      def addObservers(self,observer:Observer):
          self.observers.append(observer)
      def removeObserver(self,observer:Observer):
           self.observers.remove(observer)
      def update_temp(self,new_temp):
           self.__temperature= new_temp
           self.notify_temperature()

      def notify_temperature(self):
          for ob in self.observers:
              ob.update_temperature(self.__temperature)     