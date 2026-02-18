#Taxi Fare Calculation System
BASE_FARE = 50
DISTANCE_RATE = 10
def calculate_fare(distance: float) -> float:
    return BASE_FARE + (DISTANCE_RATE * distance)
def main():
    trips = [10, 15, 5, 20]  # Distances for multiple trips
    total_fare = 0
    for i, distance in enumerate(trips, start=1):
        fare = calculate_fare(distance)
        total_fare += fare
        print(f"Trip {i}: ${fare}")
    print(f"Total Fare: ${total_fare}")
if __name__ == "__main__":
    main()