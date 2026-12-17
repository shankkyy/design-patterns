from observer import Observer


class TVDisplay(Observer):
      def update_temperature(self,temp:float):
            print(f"TV new updated temperature is: {temp}")

