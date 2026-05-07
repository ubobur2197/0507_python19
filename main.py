class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.engine = "Benzin"

    def start_engine(self):
        return "Dvigatel ishga tushdi"

    def stop_engine(self):
        return "Dvigatel to'xtadi"

    def info(self):
        return f"Brand: {self.brand}, Model: {self.model}, Year: {self.year}, Engine: {self.engine}"

class ElectricCar(Car):
    def __init__(self, brand, model, year, battery_capacity):
        super().__init__(brand, model, year)
        self.engine = "Elektr"
        self.battery_capacity = battery_capacity

    def charge_battery(self):
        return "Batareya zaryadlanmoqda"

    def info(self):
        return f"Brand: {self.brand}, Model: {self.model}, Year: {self.year}, Engine: {self.engine}, Battery capacity: {self.battery_capacity}kWh"

class HybridCar(Car):
    def __init__(self, brand, model, year, battery_capacity):
        super().__init__(brand, model, year)
        self.engine = "Gibrid"
        self.battery_capacity = battery_capacity

    def charge_battery(self):
        return "Batareya zaryadlanmoqda"

    def info(self):
        return f"Brand: {self.brand}, Model: {self.model}, Year: {self.year}, Engine: {self.engine}, Battery capacity: {self.battery_capacity}kWh"

my_car = Car("Toyota", "Camry", 2022)
print(my_car.start_engine())
print(my_car.info())
print(my_car.stop_engine())

my_electric_car = ElectricCar("Tesla", "Model S", 2022, 100)
print(my_electric_car.start_engine())
print(my_electric_car.charge_battery())
print(my_electric_car.info())
print(my_electric_car.stop_engine())

my_hybrid_car = HybridCar("Toyota", "Prius", 2022, 50)
print(my_hybrid_car.start_engine())
print(my_hybrid_car.charge_battery())
print(my_hybrid_car.info())
print(my_hybrid_car.stop_engine())