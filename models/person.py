class Person:
    def __init__(self, name, surname, age, phone):
        self.name = name
        self.surname = surname
        self.age = age
        self.phone = phone

    def showInfo(self):
        print(f"""
        Name: {self.name}
        Surname: {self.surname}
        Age: {self._age}
        Phone: {self._phone}
        """)