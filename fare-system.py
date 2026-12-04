# CS3 Pair Assessment: Fare System
# Authors: Raffaele Ethan Drake C. Tatel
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

#Added code for get_capacity() and set_capacity() and its validation part
  def get_capacity(self):
    return self.__capacity

  def set_capacity(self, capacity):
    if type(capacity) is int and capacity > 0:
      return self.__capacity == capacity
    else:
      print("Invalid capacity.")            

  @abstractmethod
  def compute_fare(self, distance_km):
    pass
    
  @abstractmethod
  def describe(self):
    pass
    
# ===== Jeepney class (Developer A) =====
class Jeepney(Vehicle):
  def __init__(self, plate_number, capacity, route):
    super().__init__(plate_number, capacity)
    self.set_route(route)

  def get_route(self):
    return self.__route

  def set_route(self, route):
    if type(route) is str and len(route) > 0:
      self.__route = route 
    else:
      self.__route = "Route not found"

  def compute_fare(self, distance_km):
    if type(distance_km) is int or type(distance_km) is float:
      pass
    else:
      print("Invalid distance; distance must be a number or a decimal value")
      return 0

    if distance_km  < 0:
      print("Invalid distance; distance value must be greater than or equal to 0")
      return 0
    if distance_km <= 4 and distance_km > 0:
      return 13
    else:
      return 13 + 1.80*distance_km

  def describe(self):
    return f"Jeepney {self.get_plate_number()} | Route: {self.get_route()} | Seats: {self.get_capacity()}"


# ===== Tricycle class (Developer B) =====
    
# ===== Test code (Part 6 only) =====
