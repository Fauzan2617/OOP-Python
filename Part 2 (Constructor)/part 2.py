class hero :
    def __init__(self, name, power, health, defense):
        self.name = name
        self.attack_power = power
        self.health = health
        self.defense = defense

hero1 = hero ("fauzan", 10, 100, 5)
hero2 = hero ("budi", 15, 80, 3)

print (hero1.name)
print (hero2.name)
print (hero2.attack_power)
print (hero1.__dict__)