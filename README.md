# Eco-Ride Urban Mobility & Fleet Management System

## Project Overview

Eco-Ride is a Python-based Urban Mobility & Fleet Management System that manages electric vehicles such as cars and scooters across multiple fleet hubs. The project demonstrates real-world implementation of Object-Oriented Programming (OOP) concepts and advanced Python features.

This system helps manage vehicles, calculate fares, perform analytics, maintain data integrity, and persist fleet data using CSV and JSON files.

---

## Learning Outcomes

This project demonstrates:

* Object-Oriented Programming (OOP) pillars:

  * Encapsulation
  * Inheritance
  * Abstraction
  * Polymorphism
* Python Collections and Dictionaries
* File Handling using CSV and JSON
* Data Integrity and Duplicate Checks
* Sorting and Searching
* Exception Handling

---

## Features

* Add and manage electric vehicles
* Support multiple fleet hubs
* Secure sensitive vehicle data
* Specialized vehicle types:

  * Electric Car
  * Electric Scooter
* Fare calculation for trips
* Search vehicles by hub or battery level
* Categorize vehicles by type
* Fleet analytics dashboard
* Sort vehicles by model, battery, or fare
* Save and load fleet data using CSV and JSON

---

## Tech Stack

* Python
* OOP Concepts
* CSV Module
* JSON Module
* Git
* [GitHub](https://github.com?utm_source=chatgpt.com)

---

## Project Structure

```bash id="5m7afw"
EcoRide/
│
├── data/
│   ├── fleet_data.csv
│   └── fleet_data.json
│
├── ecomain_ride.py
├── file_handler.py
├── fleet_manager.py
├── vehicle.py
│
└── README.md
```

### File Description

**ecomain_ride.py**

* Main entry point of the application
* Displays menu options
* Handles user interaction

**file_handler.py**

* Handles CSV and JSON operations
* Saves and loads fleet data

**fleet_manager.py**

* Manages fleet hubs
* Vehicle addition, searching, sorting
* Analytics and duplicate checking

**vehicle.py**

* Contains Vehicle abstract class
* Contains ElectricCar and ElectricScooter classes
* Implements OOP concepts

---

## OOP Concepts Used

### Encapsulation

Sensitive data such as maintenance status and rental price are protected using private attributes and accessed through getters and setters.

### Inheritance

ElectricCar and ElectricScooter inherit common properties and methods from the Vehicle class.

### Abstraction

Vehicle is implemented as an abstract base class to enforce common functionality across all vehicle types.

### Polymorphism

Different vehicle types implement their own trip cost calculation methods.

---

## Use Cases

### UC 1: Basic Fleet Setup

Create a Vehicle with:

* Vehicle ID
* Model
* Battery Percentage

### UC 2: Encapsulation & Security

* Private attributes
* Getters and setters
* Validation checks

### UC 3: Inheritance & Specialization

Create:

* ElectricCar
* ElectricScooter

Using inheritance and `super()`.

### UC 4: Abstraction

Use abstract method:

```python id="zx6kbp"
calculate_trip_cost()
```

### UC 5: Polymorphism

Trip cost formulas:

**Electric Car**

```text id="f3uhx7"
Cost = 5 + (0.50 × distance)
```

**Electric Scooter**

```text id="6qz4w7"
Cost = 1 + (0.15 × minutes)
```

### UC 6: Fleet Management

Manage multiple hubs:

* Downtown
* Airport
* City Center

### UC 7: Data Integrity

Prevent duplicate Vehicle IDs.

### UC 8: Search Functionality

Search by:

* Hub
* Battery > 80%

### UC 9: Categorized View

Group vehicles into:

* Cars
* Scooters

### UC 10: Fleet Analytics

Track vehicle status:

* Available
* On Trip
* Under Maintenance

### UC 11: Alphabetical Sorting

Sort by vehicle model.

### UC 12: Advanced Sorting

Sort by:

* Battery
* Fare

### UC 13: CSV File Handling

Save and load fleet data using CSV.

### UC 14: JSON Integration

Save and load fleet data using JSON.

---

## Installation & Setup

Clone repository:

```bash id="wj9cc5"
git clone <repository-url>
```

Move into project:

```bash id="12r6n3"
cd EcoRide
```

Run project:

```bash id="m3d63h"
python3 ecomain_ride.py
```

---

## Sample Output

```text id="h1yror"
Welcome to Eco-Ride Urban Mobility System

1. Add Hub
2. Add Vehicle
3. Search Vehicle
4. Sort Fleet
5. Analytics
6. Save Data
7. Exit
```

---

## Git Workflow

Each Use Case is developed in separate branches.

Example:

```bash id="1wks7n"
git checkout -b UC-1-basic-fleet-setup
git add .
git commit -m "Implemented UC-1"
git push origin UC-1-basic-fleet-setup
```

Merge into master:

```bash id="8x8hcs"
git checkout master
git merge UC-1-basic-fleet-setup
```

---

## Future Enhancements

* GUI interface
* Database integration
* GPS tracking
* Admin dashboard
* REST API support

---

## Author

**AILA REDDEMMA**

---

## License

This project is developed for educational and learning purposes.
