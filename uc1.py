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

ravdeep = Contact(
    "Ravdeep",
    "Singh",
    "164, Eldeco Greens",
    "Lucknow",
    "Uttar Pradesh",
    "226010",
    "9389327700",
    "ravdeep2004@gmail.com"
)

def display(self):
        """Display contact information"""
        print(f"\nContact Details:")
        print(f"Name: {self.first_name} {self.last_name}")
        print(f"Address: {self.address}")
        print(f"City: {self.city}")
        print(f"State: {self.state}")
        print(f"Zip: {self.zip}")
        print(f"Phone: {self.number}")
        print(f"Email: {self.email}")

display(ravdeep)