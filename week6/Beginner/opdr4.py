class Persoon:
    def __init__(self, name, age, hobby):
        self.name = name
        self.age = age
        self.hobby = hobby

persoon1 = Persoon("Pietje", 18, "Programing")

print(f"Hoi, ik ben {persoon1.name} en ik ben {persoon1.age} jaar oud en mijn hobby is {persoon1.hobby}.")