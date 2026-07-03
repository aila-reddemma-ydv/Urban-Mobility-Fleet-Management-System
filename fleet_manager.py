from vehicle import ElectricCar, ElectricScooter


class FleetManager:
    def __init__(self):
        self.fleet_hubs = {}

    def add_hub(self, hub_name):
        if hub_name not in self.fleet_hubs:
            self.fleet_hubs[hub_name] = []
            print("Hub added successfully")
        else:
            print("Hub already exists")

    def add_vehicle(self, hub_name, vehicle):
        if hub_name not in self.fleet_hubs:
            print("Hub not found")
            return

        vehicles = self.fleet_hubs[hub_name]

        if vehicle in vehicles:
            print("Duplicate Vehicle ID")
            return

        vehicles.append(vehicle)
        print("Vehicle added successfully")
    #UC
    def search_by_hub(self, hub_name):
        return self.fleet_hubs.get(hub_name, [])

    def search_high_battery(self):
        result = []

        for vehicles in self.fleet_hubs.values():
            result.extend(
                filter(lambda v: v.get_battery() > 80, vehicles)
            )

        return result

    def categorized_view(self):
        categories = {
            "Car": [],
            "Scooter": []
        }

        for vehicles in self.fleet_hubs.values():
            for vehicle in vehicles:
                if isinstance(vehicle, ElectricCar):
                    categories["Car"].append(vehicle)
                else:
                    categories["Scooter"].append(vehicle)

        return categories

    def analytics(self):
        status_count = {
            "Available": 0,
            "On Trip": 0,
            "Under Maintenance": 0
        }

        for vehicles in self.fleet_hubs.values():
            for vehicle in vehicles:
                status = vehicle.get_status()

                if status in status_count:
                    status_count[status] += 1

        return status_count

    def sort_by_model(self, hub_name):
        if hub_name in self.fleet_hubs:
            return sorted(
                self.fleet_hubs[hub_name],
                key=lambda x: x.model
            )
        return []

    def sort_by_battery(self, hub_name):
        if hub_name in self.fleet_hubs:
            return sorted(
                self.fleet_hubs[hub_name],
                key=lambda x: x.get_battery(),
                reverse=True
            )
        return []