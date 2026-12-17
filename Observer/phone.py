from observer import Observer


class PhoneDisplay(Observer):
      def update_temperature(self,temp:float):
            print(f"Phone new updated temperature is: {temp}")

