from vehicle import ElectricCar, ElectricScooter
from fleet_manager import FleetManager
from file_handler import FileHandler


def main():
    manager = FleetManager()

    # Load saved data at startup
    manager.fleet_hubs = FileHandler.load_json()

    if not manager.fleet_hubs:
        manager.fleet_hubs = FileHandler.load_csv()

    print("Welcome to Eco-Ride Urban Mobility System")

    while True:
        print("\n----- MENU -----")
        print("1. Add Hub")
        print("2. Add Vehicle")
        print("3. Search Vehicles by Hub")
        print("4. Search High Battery Vehicles")
        print("5. Categorized View")
        print("6. Analytics")
        print("7. Sort By Model")
        print("8. Sort By Battery")
        print("9. Save CSV")
        print("10. Save JSON")
        print("11. Exit")

        choice = input("Enter choice: ")

        try:
            if choice == "1":
                hub = input("Enter hub name: ")
                manager.add_hub(hub)

            elif choice == "2":
                hub = input("Hub name: ")
                vtype = input("Car/Scooter: ").strip().lower()
                vid = input("Vehicle ID: ")
                model = input("Model: ")
                battery = int(input("Battery %: "))

                if vtype == "car":
                    seats = int(input("Seating capacity: "))
                    vehicle = ElectricCar(vid, model, battery, seats)

                elif vtype == "scooter":
                    speed = int(input("Speed limit: "))
                    vehicle = ElectricScooter(
                        vid, model, battery, speed
                    )

                else:
                    print("Invalid vehicle type")
                    continue

                manager.add_vehicle(hub, vehicle)

            elif choice == "3":
                hub = input("Hub name: ")
                vehicles = manager.search_by_hub(hub)

                if vehicles:
                    for v in vehicles:
                        print(v)
                else:
                    print("No vehicles found")

            elif choice == "4":
                vehicles = manager.search_high_battery()

                if vehicles:
                    for v in vehicles:
                        print(v)
                else:
                    print("No high battery vehicles")

            elif choice == "5":
                categories = manager.categorized_view()

                print("\nCars:")
                for car in categories["Car"]:
                    print(car)

                print("\nScooters:")
                for scooter in categories["Scooter"]:
                    print(scooter)

            elif choice == "6":
                analytics = manager.analytics()
                print("\nFleet Analytics:")
                for status, count in analytics.items():
                    print(f"{status}: {count}")

            elif choice == "7":
                hub = input("Hub name: ")
                vehicles = manager.sort_by_model(hub)

                for v in vehicles:
                    print(v)

            elif choice == "8":
                hub = input("Hub name: ")
                vehicles = manager.sort_by_battery(hub)

                for v in vehicles:
                    print(v)

            elif choice == "9":
                FileHandler.save_csv(manager.fleet_hubs)
                print("Saved to CSV")

            elif choice == "10":
                FileHandler.save_json(manager.fleet_hubs)
                print("Saved to JSON")

            elif choice == "11":
                # Auto-save before exit
                FileHandler.save_json(manager.fleet_hubs)
                print("Data saved. Exiting...")
                break

            else:
                print("Invalid choice")

        except ValueError:
            print("Please enter valid numeric input")

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()