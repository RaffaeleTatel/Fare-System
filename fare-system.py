# CS3 Pair Assessment: Fare System
# Authors: Mike Daniel M. Mendez
# Section: Cesium

from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Abstract base class for every public vehicle."""

    def __init__(self, plate_number, capacity):
        self.__plate_number = plate_number
        self.__capacity = capacity

    def get_plate_number(self):
        return self.__plate_number

    def set_plate_number(self, plate_number):
        self.__plate_number = plate_number

    # Added code for get_capacity() and set_capacity() and its validation part
    def get_capacity(self):
        return self.__capacity

    def set_capacity(self, capacity):
        if type(capacity) is int and capacity > 0:
            self.__capacity = capacity
        else:
            print("Invalid capacity.")

    @abstractmethod
    def compute_fare(self, distance_km):
        pass

    @abstractmethod
    def describe(self):
        pass


# ===== Jeepney class (Developer A) =====

# ===== Tricycle class (Developer B) =====
class Tricycle(Vehicle):
    def __init__(self, plate_number, capacity, barangay):
        super().__init__(plate_number, capacity)
        self.__barangay = barangay

    def get_barangay(self):
        return self.__barangay

    def set_barangay(self, barangay):
        self.__barangay = barangay

    def compute_fare(self, distance_km):
        if isinstance(distance_km, bool) or not isinstance(distance_km, (int, float)):
            print("The inputted distance is invalid.")
            return None
        if distance_km < 0:
            print("Distance cannot be negative.")
            return 0.0
        if distance_km <= 2:
            return 20.00
        return round(20.00 + (distance_km - 2) * 5.00, 2)

    def describe(self):
        return f"Tricycle {self.get_plate_number()} | Barangay {self.get_barangay()} | Seats {self.get_capacity()}"

trike = Tricycle("TRX 108", 3, "San Isidro")
print(trike.describe())
print(f"Tricycle fare, 2 km: {trike.compute_fare(2):.2f}")
print(f"Tricycle fare, 5 km: {trike.compute_fare(5.1):.2f}")
# ===== Test code (Part 6 only) =====