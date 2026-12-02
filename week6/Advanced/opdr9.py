class Person:
    def __init__(self , name):
        self.name = 'Piet'

    def greeting(self):
        print(f'Hello {self.name}!')

p = Person('Piet')
p.greeting()