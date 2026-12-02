class klant:
    def __init__(self, name, klant_ID, phoneNumber):
        self.name = name
        self.klant_ID = klant_ID
        self.phoneNumber = phoneNumber
    def __str__(self):
        return f"Klant: {self.name},ID: {self.klant_ID},phoneNumber: {self.phoneNumber}"

klant1 = klant("Pietje", 1, "0611111111")
klant2 = klant("Klaas", 2, "0611111112")
klant3 = klant("Linda", 3, "0611111113")
klant4 = klant("Moniek", 4, "0611111114")
klant5 = klant("Brenda", 5, "0611111115")

for klant in (klant1, klant2, klant3, klant4, klant5):
    print(klant)

add = input("Name:")
add1 = input("PhoneNumber:")

if add1 == 10:
    print(f"The Phone number {add1} is valid")
else:
    print(f"The Phone number {add1} is not valid")