from typing import Callable

from comptability import Comptability, Loan, SimulationConstants
from travel import TravelDistance

def carry_light_mobility(company: Comptability, year: int):
    match year:
        case 2027:
            # electrify half
            company.loans += [Loan(SimulationConstants.e_car_cost // 10, 10) for _ in range(6)]
            company.loans += [Loan(SimulationConstants.e_bus_cost // 10, 10) for _ in range(4)]
            company.state.travel.travel_distance = TravelDistance(850_000, 30, 20, 30, 20)

        case 2029 | 2030:
            # remove cars: 30% of electrification
            company.state.travel.travel_distance.distance -= 50_000
            company.state.travel.travel_distance.share_car -= 15
            company.state.travel.travel_distance.share_e_car += 15

        case 2031 | 2032:
            # remove minibuses: 20% of electrification
            company.state.travel.travel_distance.distance -= 30_000
            company.state.travel.travel_distance.share_bus -= 10
            company.state.travel.travel_distance.share_e_bus += 10

        case 2032 | 2035 | 2038:
            # buy new cars : more distance
            company.state.travel.travel_distance.distance += 30_000

        case 2040 | 2042 | 2044:
            # buy new buses : more distance
            company.state.travel.travel_distance.distance += 50_000

        case _: pass

def run_scenario(fn: Callable[[Comptability, int], None]):
    x = Comptability()

    for year in range(2027, 2051):
        fn(x, year)
        print(f"{year} : {x.result()} €")