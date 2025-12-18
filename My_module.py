
import random


def parooli_genereerimine(pikkus=12):
    sümbolid = list(".,:;!_*-+()/#¤%&")
    numbrid = list("0123456789")
    väiketähed = list("qwertyuiopasdfghjklzxcvbnm")
    suurtähed = list("QWERTYUIOPASDFGHJKLZXCVBNM")

    kõik = sümbolid + numbrid + väiketähed + suurtähed
    random.shuffle(kõik)

    parool = []
    for _ in range(pikkus):
        parool.append(random.choice(kõik))
    return ''.join(parool)

def parooli_kontroll(parool):
    if len(parool) != 12:
        print("Parool peab olema täpselt 12 märki")
        return False

def parooli_kontroll(parool):
    if len(parool) < 8:
        print("Parool peab olema vähemalt 8 märki")
        return False

    on_taht = False
    on_number = False
    on_symbol = False
    sümbolid = ".,:;!_*-+()/#¤%&"

    for märk in parool:
        if märk.isalpha():
            on_taht = True
        elif märk.isdigit():
            on_number = True
        elif märk in sümbolid:
            on_symbol = True
    if on_taht or on_number or on_symbol:
        return True
    else:
        print("Parool peab sisaldama vähemalt ühe tähe, numbri ja sümboli")
        return False


def registreerimine(kasutajad, paroolid):
    nimi = input("Sisesta kasutajanimi: ")
    i = 0
    while i < len(kasutajad):
        if kasutajad[i] == nimi:
            print("Kasutaja juba olemas")
            return
        i += 1

    valik = input("A – automaatne parool, B – oma parool: ").upper()
    if valik == "A":
        parool = parooli_genereerimine()
        print("Sinu parool:", parool)
    else:
        while True:
            parool = input("Sisesta parool: ")
            if parooli_kontroll(parool):
                break
    kasutajad.append(nimi)
    paroolid.append(parool)
    print("Registreerimine tehtud")


def autoriseerimine(kasutajad, paroolid):
    nimi = input("Kasutajanimi: ")
    parool = input("Parool: ")
    i = 0
    while i < len(kasutajad):
        if kasutajad[i] == nimi and paroolid[i] == parool:
            print("Sisselogimine OK")
            return
        i += 1
    print("Vale nimi või parool")


def parooli_muutmine(kasutajad, paroolid):
    nimi = input("Kasutajanimi: ")
    i = 0
    while i < len(kasutajad):
        if kasutajad[i] == nimi:
            while True:
                uus = input("Uus parool: ")
                if parooli_kontroll(uus):
                    paroolid[i] = uus
                    print("Parool muudetud")
                    return
        i += 1
    print("Kasutajat ei leitud")

def parooli_taastamine(kasutajad, paroolid):
    nimi = input("Kasutajanimi: ")

    i = 0
    while i < len(kasutajad):
        if kasutajad[i] == nimi:
            print("Sinu parool on:", paroolid[i])
            return
        i += 1
    print("Kasutajat ei leitud")
