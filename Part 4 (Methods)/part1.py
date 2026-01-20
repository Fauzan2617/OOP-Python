class hero :
    # Instance Class Variable
    jumlah_hero = 0
    
    def __init__ (self, name, power, health, defense):
        # Instance Variable
        self.name = name
        self.attack_power = power
        self.health = health
        self.defense = defense
        hero.jumlah_hero += 1
        
    # void function, method tanpa return
    def siapa(self):
        print("namaku adalah " + self.name)
    
    # Method dengan argumen
    def healthup(self, up):
        self.health += up
    
hero1 = hero("fauzan",10,200,100)
hero2 = hero("budi",15,150,80)

print(hero1.__dict__)
print(hero2.__dict__)
hero1.siapa()