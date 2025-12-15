contact_list = []

class Contact:
    def __init__(self, first_name, last_name, address, city, state, zip, number, email):
        self.first_name = first_name
        self.last_name = last_name
        self.address = address
        self.city = city
        self.state = state
        self.zip = zip
        self.number = number
        self.email = email


class AdressBook:
    def add_contact(self):
        first = input("First Name: ")
        last = input("Last Name: ")
        address = input("Address: ")
        city = input("City: ")
        state = input("State: ")
        zip = input("Zip: ")
        number = input("Phone Number: ")
        email = input("Email: ")

        newContact = Contact(first, last, address, city, state, zip, number, email)
        contact_list.append(newContact)
        print("Contact Added")

    def add_multiple(self):
        n = int(input("Enter the number of people to be added: "))
        for i in range(n):
            print("Enter details")
            self.add_contact()


book = AdressBook()
book.add_multiple()
