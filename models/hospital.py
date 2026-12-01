from models.appointment import Appointment

class Hospital:
    def __init__(self, name):
        self.name = name
        self.doctors = []
        self.patients = []
        self.appointments = []

        self.appointmentCounter = 1

    def addDoctor(self, doctor):
        for d in self.doctors:
            if d.doctorID == doctor.doctorID:
                print("Doctor ID already exists!")
                return

        self.doctors.append(doctor)
        print("Doctor added successfully.")

    def addPatient(self, patient):
        for p in self.patients:
            if p.patientID == patient.patientID:
                print("Patient ID already exists!")
                return

        self.patients.append(patient)
        print("Patient added successfully.")

    def showDoctors(self):
        if not self.doctors:
            print("No doctors found.")
            return

        print("\n========== ALL DOCTORS ==========")

        for doctor in self.doctors:
            doctor.showInfo()

    def showPatients(self):
        if not self.patients:
            print("No patients found.")
            return

        print("\n========== ALL PATIENTS ==========")

        for patient in self.patients:
            patient.showInfo()

    def createAppointment(self, doctorID, patientID, date):
        if not date.strip():
            print("Date cannot be empty!")
            return

        doctor = None
        patient = None

        for d in self.doctors:
            if d.doctorID == doctorID:
                doctor = d
                break

        for p in self.patients:
            if p.patientID == patientID:
                patient = p
                break

        if doctor is None:
            print("Doctor not found!")
            return

        if patient is None:
            print("Patient not found!")
            return

        appointment = Appointment(
            self.appointmentCounter,
            doctor,
            patient,
            date
        )
        
        for a in self.appointments:
            if (a.doctor.doctorID == doctorID
            and a.patient.patientID == patientID
            and a.date == date):
                print("This appointment already exists!")
                return

        self.appointments.append(appointment)

        self.appointmentCounter += 1

        print("Appointment created successfully.")

        appointment.showInfo()

    def showAppointments(self):
        if not self.appointments:
            print("No appointments found.")
            return

        print("\n========== ALL APPOINTMENTS ==========")

        for appointment in self.appointments:
            appointment.showInfo()