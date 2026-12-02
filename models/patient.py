from models.person import Person


class Patient(Person):
    def __init__(self, name, surname, age, phone,
                 patientID, bloodGroup, medicalHistory):

        super().__init__(name, surname, age, phone)

        self.patientID = patientID
        self._bloodGroup = bloodGroup
        self.__medicalHistory = medicalHistory

    def getMedicalHistory(self):
        return self.__medicalHistory

    def updateMedicalHistory(self, newHistory):

        if not isinstance(newHistory, str) or not newHistory.strip():
            raise ValueError("Medical history cannot be empty!")

        self.__medicalHistory = newHistory.strip()
        print("Medical history updated successfully.")

    def showInfo(self):
        super().showInfo()

        print(f"""
        Patient ID: {self.patientID}
        Blood Group: {self._bloodGroup}
        Medical History: {self.getMedicalHistory()}
        """)
