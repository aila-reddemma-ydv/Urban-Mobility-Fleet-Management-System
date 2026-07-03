import csv
import json
import os
from vehicle import ElectricCar, ElectricScooter


class FileHandler:

    @staticmethod
    def save_csv(fleet_hubs, filename="data/fleet.csv"):
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "hub_name",
                "vehicle_id",
                "model",
                "battery_percentage",
                "maintenance_status",
                "rental_price",
                "vehicle_type",
                "extra"
            ])

            for hub, vehicles in fleet_hubs.items():
                for vehicle in vehicles:
                    if isinstance(vehicle, ElectricCar):
                        extra = vehicle.seating_capacity
                    else:
                        extra = vehicle.max_speed_limit

                    writer.writerow([
                        hub,
                        vehicle.vehicle_id,
                        vehicle.model,
                        vehicle.get_battery(),
                        vehicle.get_status(),
                        vehicle.get_rental_price(),
                        vehicle.__class__.__name__,
                        extra
                    ])

    @staticmethod
    def load_csv(filename="data/fleet.csv"):
        fleet_hubs = {}

        if not os.path.exists(filename):
            return fleet_hubs

        with open(filename, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                hub = row["hub_name"]

                if hub not in fleet_hubs:
                    fleet_hubs[hub] = []

                if row["vehicle_type"] == "ElectricCar":
                    vehicle = ElectricCar(
                        row["vehicle_id"],
                        row["model"],
                        int(row["battery_percentage"]),
                        int(row["extra"])
                    )
                else:
                    vehicle = ElectricScooter(
                        row["vehicle_id"],
                        row["model"],
                        int(row["battery_percentage"]),
                        int(row["extra"])
                    )

                vehicle.set_status(row["maintenance_status"])
                vehicle.set_rental_price(float(row["rental_price"]))

                fleet_hubs[hub].append(vehicle)

        return fleet_hubs

    @staticmethod
    def save_json(fleet_hubs, filename="data/fleet.json"):
        data = {}

        for hub, vehicles in fleet_hubs.items():
            data[hub] = []

            for vehicle in vehicles:
                if isinstance(vehicle, ElectricCar):
                    extra = vehicle.seating_capacity
                else:
                    extra = vehicle.max_speed_limit

                data[hub].append({
                    "vehicle_id": vehicle.vehicle_id,
                    "model": vehicle.model,
                    "battery_percentage": vehicle.get_battery(),
                    "maintenance_status": vehicle.get_status(),
                    "rental_price": vehicle.get_rental_price(),
                    "vehicle_type": vehicle.__class__.__name__,
                    "extra": extra
                })

        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

    @staticmethod
    def load_json(filename="data/fleet.json"):
        fleet_hubs = {}

        if not os.path.exists(filename):
            return fleet_hubs

        with open(filename, "r") as file:
            data = json.load(file)

        for hub, vehicles in data.items():
            fleet_hubs[hub] = []

            for item in vehicles:
                if item["vehicle_type"] == "ElectricCar":
                    vehicle = ElectricCar(
                        item["vehicle_id"],
                        item["model"],
                        int(item["battery_percentage"]),
                        int(item["extra"])
                    )
                else:
                    vehicle = ElectricScooter(
                        item["vehicle_id"],
                        item["model"],
                        int(item["battery_percentage"]),
                        int(item["extra"])
                    )

                vehicle.set_status(item["maintenance_status"])
                vehicle.set_rental_price(float(item["rental_price"]))

                fleet_hubs[hub].append(vehicle)

        return fleet_hubs