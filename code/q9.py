class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Address:
    def __init__(self, street, city, zipcode):
        self.street = street
        self.city = city
        self.zipcode = zipcode

class Contact:
    def __init__(self, person, address):
        self.person = person
        self.address = address
    def display(self):
        print(f"Name: {self.person.name}, Age: {self.person.age}, Street: {self.address.street}, City: {self.address.city}, Zipcode: {self.address.zipcode}")

p = Person("Alice", 25)
a = Address("Main St", "NYC", "10001")
c = Contact(p, a)
c.display()
