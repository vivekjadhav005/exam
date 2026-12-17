#Write a Python program to display vehicle details using Multilevel Inheritance. Class Vehicle will have company and model, Class Car will have number of seats and fuel type, and Class ElectricCar will have battery capacity and driving range.

class Vehicle:
    def get_vehicle(self):
        self.company = input("Enter company name: ")
        self.model = input("Enter model: ")


class Car(Vehicle):
    def get_car(self):
        self.seats = int(input("Enter number of seats: "))
        self.fuel = input("Enter fuel type: ")


class ElectricCar(Car):
    def get_electric_car(self):
        self.battery = input("Enter battery capacity: ")
        self.range = input("Enter driving range: ")

    def display(self):
        print("\n--- Vehicle Details ---")
        print("Company:", self.company)
        print("Model:", self.model)
        print("Number of Seats:", self.seats)
        print("Fuel Type:", self.fuel)
        print("Battery Capacity:", self.battery)
        print("Driving Range:", self.range)


obj = ElectricCar()

obj.get_vehicle()
obj.get_car()
obj.get_electric_car()
obj.display()


