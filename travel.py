
from dataclasses import dataclass
from typing import Any

@dataclass
class Fleet:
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
class Emissions:
    diesel = 2.68 # KgCO2 / L
    electricity = .05 # KgCO2 / kWh

@dataclass
class CostParams:
    fleet = Fleet()
    emissions = Emissions()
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
        diesel_cost = params.diesel_cost + (params.emissions.diesel * params.carbon_tax)
        e_cost = params.e_cost + (params.emissions.electricity * params.carbon_tax)

        cost_per_km = \
            (params.fleet.share_car * _car_consumption * diesel_cost) + \
            (params.fleet.share_bus * _bus_consumption * diesel_cost) + \
            (params.fleet.share_e_car * _e_car_consumption * e_cost) + \
            (params.fleet.share_e_bus * _e_bus_consumption * e_cost)

        return params.fleet.distance * cost_per_km / 10_000 # consumptions priced / 100 km, and shares in %

def travel_emissions(fleet: Fleet, emissions: Emissions):
    consumption = \
        (_car_consumption * fleet.share_car) + \
        (_bus_consumption * fleet.share_bus)

    e_consumption = \
        (_e_car_consumption * fleet.share_e_car) + \
        (_e_bus_consumption *fleet.share_e_bus)

    emissions_per_km = \
        (consumption * emissions.diesel) + \
        (e_consumption * emissions.electricity)

    return fleet.distance * emissions_per_km