from models import FuelDispenser, CarWash


def main():

    fuel1 = FuelDispenser("Pump 1", 700, 120)
    fuel2 = FuelDispenser("Pump 2", 700, 95)

    wash1 = CarWash("Main Car Wash", 1500, 30)
    wash2 = CarWash("Quick Wash", 1200, 20)

    station_assets = [fuel1, fuel2, wash1, wash2]

    total_revenue = 0

    print("Station Revenue Report")
    print("----------------------")

    for asset in station_assets:

        revenue = asset.calculate_revenue()

        print(asset.name, "generated:", revenue)

        total_revenue = total_revenue + revenue

    print("----------------------")
    print("Total Station Revenue:", total_revenue)


if __name__ == "__main__":
    main()