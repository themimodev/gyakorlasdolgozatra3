keszlet = 50
kor=0
osszes_fogyasztas = 0

while kor<4:

    fogyaszt=int(input("Hány poharat fogyasztott el egy vendég/rendelés? "))
    if fogyaszt < 0:
        print("Hibás szám!!!")
        print(f"A készlet {keszlet} pohár változatlan.")
    else:
        maradt=keszlet-fogyaszt

        if maradt==0:
            osszes_fogyasztas += fogyaszt
            print("Elfogyott a pohár.")
        elif maradt<0:
            print("Hibás mennyiség!")
            maradt=keszlet
        elif maradt<10:
            osszes_fogyasztas += fogyaszt
            print("Ideje pótolni a készletet!")
        else:
            osszes_fogyasztas += fogyaszt
            print("Még van elég pohár.")

        keszlet = maradt
        print(f"Maradt {maradt} pohár.")
    kor += 1

print(f"Összesen {osszes_fogyasztas} pohár fogyott.")