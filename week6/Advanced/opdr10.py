class Klant:
    def __init__(self, name, klant_id, phone_number):
        self.name = name
        self.klant_ID = klant_id
        self.phoneNumber = phone_number
    def __str__(self):
        return f"Customer: {self.name},ID: {self.klant_ID},phoneNumber: {self.phoneNumber}"

klant1 = Klant("Pietje", 1, "0611111111")
klant2 = Klant("Klaas", 2, "0611111112")
klant3 = Klant("Linda", 3, "0611111113")
klant4 = Klant("Riet", 4, "0611111114")
klant5 = Klant("Brenda", 5, "0611111115")

for klant in (klant1, klant2, klant3, klant4, klant5):
    print(klant)

add = input("Name:")
add1 = input("Phone Number (10 digits):")

if len(add1) == 10:
    print(f"Your phone number {add1} is valid")
elif add1 != 10:
    print(f"Your phone number ({add1}) is invalid (10 digits)")
