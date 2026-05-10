# car_rental/models/car.py

class Car:
    def __init__(self, id, make, model, price_per_day, is_available):
        self.id = id
        self.make = make
        self.model = model
        self.price_per_day = price_per_day
        self.is_available = bool(is_available)