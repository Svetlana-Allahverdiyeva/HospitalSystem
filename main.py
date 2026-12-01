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

            if not name.strip() or not surname.strip():
                  print("Name and surname cannot be empty!")
                  continue
            
            age = int(input("Enter age: "))
            
            if age <= 0:
                  print("Age must be greater than zero!")
                  continue
            
            phone = input("Enter phone: ")
            if not phone.strip():
                  print("Phone cannot be empty!")
                  continue

            doctorID = int(input("Enter Doctor ID: "))
            if doctorID <= 0:
                  print("Doctor ID must be greater than zero!")
                  continue
            
            specialization = input("Enter specialization: ")
            if not specialization.strip():
                  print("Specialization cannot be empty!")
                  continue
            
            experience = int(input("Enter experience: "))
            if experience < 0:
                  print("Experience cannot be negative!")
                  continue

            doctor = Doctor(
                name, surname, age, phone,
                doctorID, specialization, experience
            )

            hospital.addDoctor(doctor)

        elif choice == "2":

            print("\n--- ADD PATIENT ---")

            name = input("Enter name: ")
            surname = input("Enter surname: ")

            if not name.strip() or not surname.strip():
                  print("Name and surname cannot be empty!")
                  continue
            
            age = int(input("Enter age: "))
            if age <= 0:
                  print("Age must be greater than zero!")
                  continue
            
            phone = input("Enter phone: ")
            if not phone.strip():
                  print("Phone cannot be empty!")
                  continue

            patientID = int(input("Enter Patient ID: "))
            if patientID <= 0:
                  print("Patient ID must be greater than zero!")
                  continue
            
            bloodGroup = input("Enter blood group: ")
            medicalHistory = input("Enter medical history: ")
            if not medicalHistory.strip():
                  print("Medical history cannot be empty!")
                  continue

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
            if not date.strip():
                 print("Date cannot be empty!")
                 continue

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
