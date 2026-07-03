from abc import ABC, abstractmethod


class Vehicle(ABC):
    def __init__(self, vehicle_id, model, battery_percentage):
        self.vehicle_id = vehicle_id
        self.model = model
        self.__battery_percentage = battery_percentage
        self.__maintenance_status = "Available"
        self.__rental_price = 0

    # Encapsulation
    def get_battery(self):
        return self.__battery_percentage

    def set_battery(self, value):
        if 0 <= value <= 100:
            self.__battery_percentage = value
        else:
            print("Invalid battery percentage")

    def get_status(self):
        return self.__maintenance_status

    def set_status(self, value):
        self.__maintenance_status = value

    def get_rental_price(self):
        return self.__rental_price

    def set_rental_price(self, value):
        if value >= 0:
            self.__rental_price = value
        else:
            print("Invalid rental price")

    # UC7
    def __eq__(self, other):
        return self.vehicle_id == other.vehicle_id

    # UC11
    def __str__(self):
        return (
            f"ID: {self.vehicle_id}, "
            f"Model: {self.model}, "
            f"Battery: {self.get_battery()}%, "
            f"Status: {self.get_status()}, "
            f"Rent: {self.get_rental_price()}"
        )

    @abstractmethod
    def calculate_trip_cost(self, distance):
        pass


class ElectricCar(Vehicle):
    def __init__(self, vehicle_id, model, battery_percentage, seating_capacity):
        super().__init__(vehicle_id, model, battery_percentage)
        self.seating_capacity = seating_capacity

    def calculate_trip_cost(self, distance):
        return 5 + (0.5 * distance)


class ElectricScooter(Vehicle):
    def __init__(self, vehicle_id, model, battery_percentage, max_speed_limit):
        super().__init__(vehicle_id, model, battery_percentage)
        self.max_speed_limit = max_speed_limit

    def calculate_trip_cost(self, minutes):
        return 1 + (0.15 * minutes)