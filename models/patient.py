from models.person import Person

class Patient(Person):
    def __init__(self, name, surname, age, phone, patientID, bloodGroup, medicalHistory):
        super().__init__(name, surname, age, phone)
        self.patientID = patientID # public
        self._bloodGroup = bloodGroup # protected 
        self.__medicalHistory = medicalHistory # private

    def showInfo(self):
        print(f"""
        Patient ID: {self.patientID}
        Name: {self.name} {self.surname}
        Age: {self.age}
        Phone: {self.phone}
        Blood Group: {self._bloodGroup}
        Medical History: {self.__medicalHistory}
        """)

    def getMedicalHistory(self):
        return self.__medicalHistory

    def updateMedicalHistory(self, newHistory):
        self.__medicalHistory = newHistory
        print("Medical history updated successfully.")