# Hospital Management System

## Project Description

Hospital Management System is a simple Python-based application developed using Object-Oriented Programming (OOP) principles.

The system allows users to manage doctors, patients, and appointments through a menu-driven console interface.

## Project Structure

```text
HospitalSystem/
│
├── models/
│   ├── __init__.py
│   ├── person.py
│   ├── doctor.py
│   ├── patient.py
│   ├── appointment.py
│   └── hospital.py
│
├── main.py
└── README.md
```

## Features

- Add new doctors
- Add new patients
- Display all doctors
- Display all patients
- Create appointments
- Display all appointments
- Validate user inputs
- Handle invalid input using `try-except`

## OOP Concepts Used

### 1. Encapsulation

Patient's medical history is protected using a private attribute (`__medicalHistory`).

Getter and setter-like methods are used to access and update medical information.

### 2. Inheritance

`Doctor` and `Patient` classes inherit from the `Person` class.

This allows them to reuse common attributes and methods.

### 3. Composition

The `Hospital` class contains lists of doctors, patients, and appointments.

The `Appointment` class also works with Doctor and Patient objects.

### 4. Access Modifiers

- **Public:** `name`, `surname`, `patientID`
- **Protected:** `_bloodGroup`
- **Private:** `__medicalHistory`

### 5. Method Overriding

The `Doctor` and `Patient` classes override the `showInfo()` method inherited from `Person`.

## How to Run

1. Clone or download the project.
2. Open the project folder in your IDE.
3. Run the following command:

```bash
python main.py
```

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- Lists
- Classes and Objects
- Exception Handling

## Author

Developed as a Python OOP practice project.