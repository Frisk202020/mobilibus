
from dataclasses import dataclass
from typing import Any

@dataclass
class TravelDistance:
    distance: int = 850000 # km
    share_car: float = 60
    share_bus: float = 40
    share_e_car: float = 0
    share_e_bus: float = 0
    __initialized = False

    def __validate(self):
        return \
            self.share_car >= 0 and self.share_bus >= 0 and self.share_e_car >= 0 and self.share_e_bus >= 0 and \
            self.share_car + self.share_bus + self.share_e_car + self.share_e_bus == 100.
        
    def __post_init__(self):
        if not self.__validate():
            raise Exception("Travel distance share must sum to 100%")

        self.__initialized = True

    def __setattr__(self, name: str, value: Any) -> None:
        super().__setattr__(name, value)
        if self.__initialized: self.__validate()

@dataclass 
class TravelEmissions:
    travel_distance = TravelDistance()
    emissions = 2.68 # KgCO2 / L
    e_emissions = .05 # KgCO2 / kWh

@dataclass
class CostParams:
    travel = TravelEmissions()
    diesel_cost = 3.58 # € / L
    e_cost = .20 # € / kWh
    carbon_tax = 0. # € / KgCO2

# L / 100 km
_car_consumption = 30 
_bus_consumption = 10

# kWh / 100 km
_e_car_consumption = 45
_e_bus_consumption = 150

def travel_cost(params: CostParams):
        diesel_cost = params.diesel_cost + (params.travel.emissions * params.carbon_tax)
        e_cost = params.e_cost + (params.travel.e_emissions * params.carbon_tax)

        cost_per_km = \
            (params.travel.travel_distance.share_car * _car_consumption * diesel_cost) + \
            (params.travel.travel_distance.share_bus * _bus_consumption * diesel_cost) + \
            (params.travel.travel_distance.share_e_car * _e_car_consumption * e_cost) + \
            (params.travel.travel_distance.share_e_bus * _e_bus_consumption * e_cost)

        return params.travel.travel_distance.distance * cost_per_km / 10_000 # consumptions priced / 100 km, and shares in %

def travel_emissions(params: TravelEmissions):
    consumption = \
        (_car_consumption * params.travel_distance.share_car) + \
        (_bus_consumption * params.travel_distance.share_bus)

    e_consumption = \
        (_e_car_consumption * params.travel_distance.share_e_car) + \
        (_e_bus_consumption *params.travel_distance.share_e_bus)

    emissions = \
        (consumption * params.emissions) + \
        (e_consumption * params.e_emissions)

    return params.travel_distance.distance * emissions