class hero : # Template class untuk hero
    pass


hero1 = hero() # Objek untuk class hero

hero1.name = "fauzan" # Menambahkan atribut name pada objek hero1
hero1.health = 100 # Menambahkan atribut health pada objek hero1

print(hero1.__dict__)
print(f"Name : {hero1.name}")
