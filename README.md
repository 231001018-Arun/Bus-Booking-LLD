# Bus Reservation System (Python Console Project)

## Overview

A console-based **Bus Reservation System** developed using Python and Object-Oriented Programming concepts. The project simulates a basic transport ticket booking workflow including passenger registration, bus search, ticket booking, fare checking, boarding pass generation, cancellation, and refund calculation.

This project is structured into multiple Python modules to improve code organization and readability.

---

## Features

* Passenger details collection
* Search buses based on source location
* Book tickets
* Confirm booking status
* Generate boarding pass
* View route fare
* Cancel tickets
* Refund calculation based on cancellation time
* Modular file structure using classes

---

## Project Structure

```text
Bus Reservation System/
│── main.py          # Main driver program
│── passenger.py     # Passenger class
│── bus.py           # Bus class
│── booking.py       # Booking class
│── route.py         # Route class
│── schedule.py      # Schedule class
│── cancel.py        # Cancellation logic
│── database.py      # In-memory data storage
```

---

## Technologies Used

* Python 3
* OOP Concepts

  * Classes & Objects
  * Constructors
  * Encapsulation
  * Module-based architecture

---

## How to Run

1. Install Python 3 on your system.
2. Download or clone the project.
3. Open terminal in the project folder.
4. Run:

```bash
python main.py
```

5. Follow on-screen menu options.

---

## Main Modules

### Passenger

Stores passenger information such as:

* Passenger ID
* Name
* Phone Number
* Email
* Proof ID

### Bus

Stores bus details:

* Bus ID
* Bus Number
* Bus Type
* Total Seats

### Route

Contains:

* Source
* Destination
* Stops
* Distance
* Duration

### Schedule

Stores travel timing and fare details.

### Booking

Handles booking information:

* PNR Number
* Seat Count
* Fare
* Booking Status
* Boarding Pass

### Cancel

Used for cancellation and refund handling.

---

## Sample Workflow

1. Enter passenger details
2. Search available buses
3. Book ticket
4. Confirm booking
5. Generate boarding pass
6. Cancel if required
7. Check refund amount

---

