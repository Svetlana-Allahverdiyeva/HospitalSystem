
from models.appointment import Appointment


class Hospital:
    def __init__(self, name):
        self.name = name

        self._doctors = []
        self._patients = []
        self._appointments = []

        self.__appointmentCounter = 1

    def addDoctor(self, doctor):

        for d in self._doctors:
            if d.doctorID == doctor.doctorID:
                print("Doctor ID already exists!")
                return

        self._doctors.append(doctor)
        print("Doctor added successfully.")


    def addPatient(self, patient):

        for p in self._patients:
            if p.patientID == patient.patientID:
                print("Patient ID already exists!")
                return

        self._patients.append(patient)
        print("Patient added successfully.")


    def showDoctors(self):

        if not self._doctors:
            print("No doctors found.")
            return

        print("\n========== ALL DOCTORS ==========")

        for doctor in self._doctors:
            doctor.showInfo()

    def showPatients(self):

        if not self._patients:
            print("No patients found.")
            return

        print("\n========== ALL PATIENTS ==========")

        for patient in self._patients:
            patient.showInfo()

    def createAppointment(self, doctorID, patientID, date):

        if not isinstance(date, str) or not date.strip():
            print("Date cannot be empty!")
            return

        doctor = None
        patient = None

        for d in self._doctors:
            if d.doctorID == doctorID:
                doctor = d
                break

        for p in self._patients:
            if p.patientID == patientID:
                patient = p
                break

        if doctor is None:
            print("Doctor not found!")
            return

        if patient is None:
            print("Patient not found!")
            return

        clean_date = date.strip()

        for a in self._appointments:
            if (
                a.doctor.doctorID == doctorID
                and a.patient.patientID == patientID
                and a.date == clean_date
            ):
                print("This appointment already exists!")
                return

        appointment = Appointment(
            self.__appointmentCounter,
            doctor,
            patient,
            clean_date
        )

        self._appointments.append(appointment)

        self.__appointmentCounter += 1

        print("Appointment created successfully.")

        appointment.showInfo()

  
    def showAppointments(self):

        if not self._appointments:
            print("No appointments found.")
            return

        print("\n========== ALL APPOINTMENTS ==========")

        for appointment in self._appointments:
            appointment.showInfo()
