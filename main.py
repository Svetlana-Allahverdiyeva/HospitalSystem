from models.doctor import Doctor
from models.patient import Patient
from models.hospital import Hospital

hospital = Hospital("City Hospital")


while True:

    print("""
========== HOSPITAL MANAGEMENT SYSTEM ==========

1. Add Doctor
2. Add Patient
3. Show All Doctors
4. Show All Patients
5. Create Appointment
6. Show All Appointments
0. Exit

=================================================
""")

    choice = input("Enter your choice: ")

    try:

        if choice == "1":

            print("\n--- ADD DOCTOR ---")

            name = input("Enter name: ")
            surname = input("Enter surname: ")
            age = int(input("Enter age: "))
            phone = input("Enter phone: ")

            doctorID = int(input("Enter Doctor ID: "))
            specialization = input("Enter specialization: ")
            experience = int(input("Enter experience: "))

            doctor = Doctor(
                name, surname, age, phone,
                doctorID, specialization, experience
            )

            hospital.addDoctor(doctor)

        elif choice == "2":

            print("\n--- ADD PATIENT ---")

            name = input("Enter name: ")
            surname = input("Enter surname: ")
            age = int(input("Enter age: "))
            phone = input("Enter phone: ")

            patientID = int(input("Enter Patient ID: "))
            bloodGroup = input("Enter blood group: ")
            medicalHistory = input("Enter medical history: ")

            patient = Patient(
                name, surname, age, phone,
                patientID, bloodGroup, medicalHistory
            )

            hospital.addPatient(patient)

        elif choice == "3":

            hospital.showDoctors()

        elif choice == "4":

            hospital.showPatients()

        elif choice == "5":

            print("\n--- CREATE APPOINTMENT ---")

            doctorID = int(input("Enter Doctor ID: "))
            patientID = int(input("Enter Patient ID: "))

            date = input("Enter date and time: ")

            hospital.createAppointment(
                doctorID, patientID, date
            )

        elif choice == "6":

            hospital.showAppointments()

        elif choice == "0":

            print("Thank you for using Hospital Management System!")
            break

        else:

            print("Invalid choice! Please try again.")

    except ValueError:
        print("Invalid input! Please enter the correct data type.")

    except Exception as e:
        print("An error occurred:", e)
