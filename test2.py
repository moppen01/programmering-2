class Person:
    def __init__(self):
        self.förnamn = ''
        self.partner = None

person1 = Person()
person1.förnamn = 'Moa'

person2 = Person()
person2.förnamn = 'MinecraftSteve'

person1.partner = person2
person2.partner = person1

if person1.partner == None:
    print(person1.förnamn, 'är singel')
else:
    print(person1.förnamn, 'är tillsammans med ', person1.partner.förnamn)

if person2.partner == None:
    print(person2.förnamn, 'är singel')
else:
    print(person2.förnamn, 'är tillsammans med ', person2.partner.förnamn)