class Persoon:
    def __init__(self, name, age):
        self.name = name
        self.age = age

persoon1 = Persoon("Pietje", 18)

print(f"Hoi, ik ben {persoon1.name} en ik ben {persoon1.age}")