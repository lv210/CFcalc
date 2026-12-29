import json

with open("comuni_belfiore.json", encoding="utf-8") as file:
    Belf = json.load(file)

with open("codici_esteri.json", encoding="utf-8") as file:
    Intern = json.load(file)

def ctrlLetter(x, y):
    if y % 2 == 1:
        match x:
            case "0" | "A":
                return 1
            case "1" | "B":
                return 0
            case "2" | "C":
                return 5
            case "3" | "D":
                return 7
            case "4" | "E":
                return 9
            case "5" | "F":
                return 13
            case "6" | "G":
                return 15
            case "7" | "H":
                return 17
            case "8" | "I":
                return 19
            case "9" | "J":
                return 21
            case "K":
                return 2
            case "L":
                return 4
            case "M":
                return 18
            case "N":
                return 20
            case "O":
                return 11
            case "P":
                return 3
            case "Q":
                return 6
            case "R":
                return 8
            case "S":
                return 12
            case "T":
                return 14
            case "U":
                return 16
            case "V":
                return 10
            case "W":
                return 22
            case "X":
                return 25
            case "Y":
                return 24
            case "Z":
                return 23
    else:
        if x == "0" or x == "1" or x == "2" or x == "3" or x == "4" or x == "5" or x == "6" or x == "7" or x == "8" or x == "9 ":
            return int(x)
        else:
            match x:
                case "A":
                    return 0
                case "B":
                    return 1
                case "C":
                    return 2
                case "D":
                    return 3
                case "E":
                    return 4
                case "F":
                    return 5
                case "G":
                    return 6
                case "H":
                    return 7
                case "I":
                    return 8
                case "J":
                    return 9
                case "K":
                    return 10
                case "L":
                    return 11
                case "M":
                    return 12
                case "N":
                    return 13
                case "O":
                    return 14
                case "P":
                    return 15
                case "Q":
                    return 16
                case "R":
                    return 17
                case "S":
                    return 18
                case "T":
                    return 19
                case "U":
                    return 20
                case "V":
                    return 21
                case "W":
                    return 22
                case "X":
                    return 23
                case "Y":
                    return 24
                case "Z":
                    return 25


        
def mesCheck(mm):
    match mm:
        case "01":
            return "A"
        case "02":
            return "B"
        case "03":
            return "C"
        case "04":
            return "D"
        case "05":
            return "E"
        case "06":
            return "H"
        case "07":
            return "L"
        case "08":
            return "M"
        case "09":
            return "P"
        case "10":
            return "R"
        case "11":
            return "S"
        case "12":
            return "T"


print("Questo programma calcola il codice fiscale dell'utente. Inserisci i seguenti dati e troverò il codice fiscale. (NOTA: PER ALCUNI FATTORI COME OMOCODIA, IL CODICE POTREBBE NON ESSERE DEL TUTTO ESATTO)")

print("nome")
nome = list(input().upper())

print("cognome")
cogn = list(input().upper())

print("data di nascita (gg/mm/aaaa)")
dob = list(input())
while len(dob) != 10:
    print("Data di nascita errata, deve contenere solo numeri (se cifre singole aggiungere 0) e '/' per dividere i numeri.")
    dob = list(input())

while True:
    print("inserisci il tuo sesso (indicato con SOLO m/f)")
    mf = (input().upper())
    if mf == "F" or mf == "M":
        break


while True:
    print("Se sei italiano, scrivi S. Altrimenti scrivi N.")
    usrIT = (input().upper())
    if usrIT == "S" or usrIT == "N":
        break

if usrIT == "S":
    usrIT = True
else:
    usrIT = False



if usrIT == True:
    print("Inserisci il comune di provenienza")
    codPreCat = input().strip().casefold()   

    for i in range(len(Belf) -1, -1, -1):
        if Belf[i]["nome"].strip().casefold() == codPreCat:
            codCat = Belf[i]["codice_belfiore"]
if usrIT == False:
    print("Inserisci il paese di provenienza")
    codPreCat = input().strip().casefold()   

    for i in range(len(Intern) -1, -1, -1):
        if Intern[i]["nome"].strip().casefold() == codPreCat:
            codCat = Intern[i]["codice"]


for i in range(len(nome) - 1, -1, -1):
    if nome[i] == "A" or nome[i] == "E" or nome[i] == "I" or nome[i] == "O" or nome[i] == "U" or nome[i] == " ":
        if len(nome) > 3:
            nome.pop(i)

if len(nome) > 3:
    nome.pop(1)
    for i in range(len(nome) -1, -1, -1):
        if len(nome) > 3:
            nome.pop(i)

for i in range (len(nome) - 1, -1, -1):
    match nome[i]:
        case "A":
            nome.pop(i)
            nome.append("A")
        case "E":
            nome.pop(i)
            nome.append("E")
        case "I":
            nome.pop(i)
            nome.append("I")
        case "O":
            nome.pop(i)
            nome.append("O")
        case "U":
            nome.pop(i)
            nome.append("U")

while len(nome) < 3:
    nome.append("X")

for i in range(len(cogn) - 1, -1, -1):
    if cogn[i] == "A" or cogn[i] == "E" or cogn[i] == "I" or cogn[i] == "O" or cogn[i] == "U":
        if len(cogn) > 3:
            cogn.pop(i)

if len(cogn) > 3:
    for i in range(len(cogn) -1, -1, -1):
        if len(cogn) > 3:
            cogn.pop(i)



for i in range (len(cogn) - 1, -1, -1):
    match cogn[i]:
        case "A":
            cogn.pop(i)
            cogn.append("A")
        case "E":
            cogn.pop(i)
            cogn.append("E")
        case "I":
            cogn.pop(i)
            cogn.append("I")
        case "O":
            cogn.pop(i)
            cogn.append("O")
        case "U":
            cogn.pop(i)
            cogn.append("U")

while len(cogn) < 3:
    cogn.append("X")

for i in range(len(dob) -1, -1, -1):
    if dob[i] == "/":
        dob.pop(i)


anno = (dob[6]) + (dob[7])

gg = (dob[0]) + (dob[1])

tmpMes = (dob[2]) + (dob[3])

mes = mesCheck(tmpMes)

if mf == "F":
    gg = int(gg)
    gg += 40


cogn = "".join(cogn)

nome = "".join(nome)


tempCF = (str(cogn) + str(nome) + str(anno) + str(mes) + str(gg) + str(codCat))

ctrlLetNum = 0

for i in range(len(tempCF) -1, -1, -1):
    x = tempCF[i]
    y = i + 1
    ctrlLetNum += ctrlLetter(x, y)

ctrlLetNum = ctrlLetNum % 26
ctrlLett = chr(ctrlLetNum + 97).upper()

cfRes = (tempCF + ctrlLett)



print(cfRes)

