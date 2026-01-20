class hero :
    # Instance Class Variable
    jumlah_hero = 0
    
    def __init__(self, name, power, health, defense):
        # Instance Variable
        self.name = name
        self.attack_power = power
        self.health = health
        self.defense = defense
        hero.jumlah_hero += 1
        print ("Membuat hero dengan nama = " + self.name)
        

hero1 = hero ("fauzan", 10, 100, 5)
print (hero1.jumlah_hero)
hero2 = hero ("budi", 15, 80, 3)
print (hero2.jumlah_hero)