#this is an interface


from abc import ABC,abstractmethod


class Observer(ABC):
      @abstractmethod
      def update_temperature(self,temp):
          pass