#Kirjuta programm, mis küsib kasutajalt tema nime ja tervitab teda nimepidi.
#algus
#Küsi kasutajalt tema nimi
#Salvesta kasutaja sisestatud nimi muutujasse first_name
#Väljasta tervitus "Hello, <eesnimi>!"
#lõpp

first_name = input("Palun sisesta oma eesnimi: ")
Surname = input("Palun sisesta oma perekonnanimi: ")
#print("Tere, " + first_name + "!")
#f-string
print(f"Tere, {first_name} {Surname}!")