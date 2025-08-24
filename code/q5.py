class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Employee(Person):
    def __init__(self, name, age, eid, salary):
        super().__init__(name, age)
        self.eid = eid
        self.salary = salary
    def display_employee(self):
        print(f"Name: {self.name}, Age: {self.age}, Employee ID: {self.eid}, Salary: {self.salary}")

e = Employee("John", 30, "E101", 50000)
e.display_employee()
