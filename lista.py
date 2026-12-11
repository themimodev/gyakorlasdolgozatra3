lista=[1, 52, 4, 88, 102, 1254, 2]

i=0

while i<len(lista):
    print(lista[i], end=" ")
    i+=1

print()

lista=[1, 52, 4, 88, 102, 1254, 2]

i=0
osszeg=0

while i<len(lista):
    osszeg+=lista[i]
    i+=1

print(osszeg, end=" ")

print()

lista=[1, 52, 4, 88, 102, 1254, 2]

i=0
osszeg=0

while i<len(lista):
    osszeg+=lista[i]
    atlag = osszeg / len(lista)
    i+=1

print(round(atlag, 2))

lista=[1, 52, 4, 88, 102, 1254, 2]

i=0
osszeg=0

while i<len(lista):
    osszeg+=lista[i]
    i+=1

atlag = osszeg / len(lista)

szamlalo=0
i=0

while i<len(lista):
    if lista[i] > atlag:
        szamlalo+=1
    i+=1

print(szamlalo)

lista=[1, 52, 4, 88, 102, 1254, 2]

i=0
legnagyobb=lista[0]
hely=0

while i<len(lista):
    if lista[i]>legnagyobb:
        legnagyobb = lista[i]
        hely=i
    i+=1

print(legnagyobb, hely)