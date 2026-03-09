from abc import ABC, abstractmethod


class StationAsset(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def calculate_revenue(self):
        pass


class FuelDispenser(StationAsset):

    def __init__(self, name, price_per_liter, liters_sold):
        super().__init__(name)
        self.price_per_liter = price_per_liter
        self.liters_sold = liters_sold

    def calculate_revenue(self):
        revenue = self.price_per_liter * self.liters_sold
        return revenue


class CarWash(StationAsset):

    def __init__(self, name, price_per_wash, cars_washed):
        super().__init__(name)
        self.price_per_wash = price_per_wash
        self.cars_washed = cars_washed

    def calculate_revenue(self):
        revenue = self.price_per_wash * self.cars_washed
        return revenue