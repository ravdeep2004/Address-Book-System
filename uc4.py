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


class AddressBook:
    def add_contact():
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

    def delete_contact():
        name = input("Enter First Name to Delete: ")
        for contact in contact_list:
            if contact.first_name == name:
                contact_list.remove(contact)
                print("Contact Deleted")
                return
        print("Contact Not Found")


AddressBook.add_contact()
AddressBook.delete_contact()
