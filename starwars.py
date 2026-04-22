class Karakter:
    def __init__(self,nev:str,rend:str,lezerkard:str,midiklorian:int):
        self.Nev = nev
        self.Rend = rend
        self.Lezerkard = lezerkard
        self.Midiklorian = midiklorian
    def __str__(self):
        return f"{self.Nev:20}| {self.Rend:6}| {self.Lezerkard:6}| {self.Midiklorian}"

#Írj egy függvényt, ami meghíváskor visszaadja az átlagos midikloriánszámot!
def atlagosMidiklorian():
    osszeg = 0
    for karakter in karakterek:
        osszeg += karakter.Midiklorian
    return osszeg/len(karakterek)

#Írj egy függvényt, ami kiírja azokat, akiknek a midiklorián száma nagyobb az átlagnál!
def atlagfelettimid():
    for karakter in karakterek:
        if karakter.Midiklorian > atlagosMidiklorian():
            print(karakter)
#adatok beolvasása fájlból és mentése objektumlistába
karakterek = []
with open("star-wars.csv","r",encoding = "utf-8") as fajl:
    fajl.readline()
    for sor in fajl:
        darabol = sor.split(',')
        peldany = Karakter(darabol[0],darabol[1],darabol[2],int(darabol[3]))
        karakterek.append(peldany)

#Listázd ki a Jediket. Hány Jedi van összesen?
jediDb = 0
for karakter in karakterek:
    if karakter.Rend == "Jedi":
        print(karakter)
        jediDb+=1
print(f"Jedik száma: {jediDb}")

#Melyik Sith rendelkezik a legnagyobb midikloriánszámmal?
maxMidiklorian = 0
legerosebbSith = ''
for karakter in karakterek:
    if karakter.Rend == "Sith" and karakter.Midiklorian>maxMidiklorian:
        maxMidiklorian = maxMidiklorian
        legerosebbSith =karakter.Nev
print(f"A legerosebb Sith: {legerosebbSith}, midiklorian szám:{maxMidiklorian}")

#Kik azok a Jedik, akik piros lézerkardot birtokolnak?

for karakter in karakterek:
    if karakter.Rend == 'jedi' and karakter.Lezerkard == "Piros":
        print(karakter)

#Melyik Jedi rendelkezik a legkisebb midikloriánszámmal?
minMidiklorian = 2000
leggyengebbjedi = ""
for karakter in karakterek:
    if karakter.Rend == "jedi" and karakter.Midiklorian < minMidiklorian:
        minMidiklorian = karakter.Midiklorian
        leggyengbbjedi = karakter.Nev
print(f"A leggyengebb jedi: {leggyengebbjedi}, midiklorian szám:{minMidiklorian}")

#Milyen színű lézerkardja van Ashoka Tanonak?

for karakter in karakterek:
    if karakter.Nev == "Ahsoka Tano":
        print(f"Ahsoka Tano kardja: {karakter.Lezerkard}")

atlagfelettimid()
