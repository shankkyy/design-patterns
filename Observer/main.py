from observer import Observer
from WeatherStation import WeatherStation
from tv import TVDisplay
from phone import PhoneDisplay
ws= WeatherStation()
observer1=TVDisplay()
observer2=PhoneDisplay()
ws.addObservers(observer1)

ws.update_temp(35)

ws.addObservers(observer2)
ws.update_temp(40)
ws.removeObserver(observer1)
ws.update_temp(45)