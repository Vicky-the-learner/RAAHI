# System Modules

## Module 1 – Vehicle Simulator

### Purpose

Simulates a moving vehicle by generating virtual sensor and GPS data.

### Input

None

### Output

- Acceleration (X, Y, Z)
- Gyroscope (X, Y, Z)
- GPS Coordinates
- Speed

---

## Module 2 – Crash Detection Engine

### Purpose1

Analyzes sensor data and determines whether the vehicle is in normal driving, hard braking, or a crash.

### Input1

Sensor Data

### Output1

- Normal
- Hard Brake
- Crash

---

## Module 3 – Communication Layer

### Purpose2

Packages accident information into JSON and sends it to the backend.

### Input2

Crash Status

### Output2

JSON Payload

---

## Module 4 – Backend API

### Purpose3

Receives accident reports, validates them, and stores them in the database.

### Input3

JSON Payload

### Output3

Database Record

---

## Module 5 – Database

### Purpose4

Stores all accident records and vehicle information.

### Input4

Backend Data

### Output4

Stored Records

---

## Module 6 – Dashboard

### Purpose5

Displays live vehicle status, incidents, and alerts.

### Input5

Database Records

### Output5

Dashboard Interface

---

## Module 7 – Emergency Alert

### Purpose6

Displays emergency notifications whenever a crash is detected.

### Input6

Incident Data

### Output6

Emergency Alert
