from DiscountService  import DiscountService
from Diwali import Diwali
from Holi import Holi
from DiscountStrategy import DiscountStrategy
from First_100 import First_100

holi_strategy=Holi()
diwali_strategy=Diwali()
first_100=First_100()
discount_service =DiscountService(holi_strategy)

discount_service.process()

discount_service.set_strategy(first_100)
discount_service.process()