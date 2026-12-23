from dataclasses import dataclass
from travel import CostParams, travel_cost

@dataclass
class Loan:
    rate: int # €
    left: int # years

@dataclass(frozen=True)
class SimulationConstants:
    distance_to_revenue_rate = 5 # translate total distance to CA. Base is 4.2M€ / 850 000 km
    e_car_cost = 180_000
    e_bus_cost = 150_000

class Comptability:
    salaries = 2_150_000
    maintenance = 540_000
    loans: list[Loan] = []
    inssurance = 240_000
    charges = 110_000
    state = CostParams()

    def result(self):
        result: float = self.state.travel.travel_distance.distance * SimulationConstants.distance_to_revenue_rate
        result -= self.salaries + self.maintenance + self.inssurance + self.charges

        for x in self.loans:
            if x.left == 0: continue

            x.left -= 1
            result -= x.rate

        result -= travel_cost(self.state)

        return result
