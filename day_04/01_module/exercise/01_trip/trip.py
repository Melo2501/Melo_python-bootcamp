# TODO: Import km_to_miles and liters_per_100_km from converter
import converter

def main():
    distance = 250
    fuel = 20

    km = converter.km_to_miles(distance)
    liter = converter.liters_per_100_km(fuel,distance)

    # TODO: Print "250 km is 155.4 miles"
    print(f"{distance} is {km} miles")

    # TODO: Print "Fuel use: 8.0 L per 100 km"
    print(f"Fuel use:  {liter} per 100 km")

if __name__ =="__main__":
    main()