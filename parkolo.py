nap=0
teljes_ferohely = 20
osszes_szabad = 0
telt_haz_napok=0

while nap<3:
    foglalt_ferohely = int(input("Hány foglalt hely van? "))
    szabad_ferohely = teljes_ferohely - foglalt_ferohely
    print(f"A(z) {nap+1}. napon a szabad férőhelyek száma: {szabad_ferohely}.")
    if szabad_ferohely == 0:
        telt_haz_napok += 1
        print("Megtelt a hely!")
    elif szabad_ferohely < 0:
        print("Hiba: több a foglalt hely, mint a teljes férőhely!")
    elif szabad_ferohely < 5:
        print("Figyelem, már kevés a szabad hely!")
    else:
        print("Még van elég szabad hely.")
    osszes_szabad += szabad_ferohely
    nap+=1

print(f"Összesen mennyi szabad férőhely maradt meg a 3 nap alatt: {osszes_szabad}")
print(f"Hány napon volt telt ház: {telt_haz_napok}")


