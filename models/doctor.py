from models.person import Person

class Doctor(Person):
    def __init__(self, name, surname, age, phone, doctorID, specialization, experience):
        super().__init__(name, surname, age, phone)
        self.doctorID = doctorID
        self.specialization = specialization
        self.experience = experience

    def showInfo(self):
        super().showInfo()
        
        print(f"""
        Doctor ID: {self.doctorID}
        Specialization: {self.specialization}
        Experience: {self.experience} years
        """)