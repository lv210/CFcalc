import json

with open("comuni_belfiore.json", encoding="utf-8") as file:
    Belf = json.load(file)

with open("codici_esteri.json", encoding="utf-8") as file:
    Intern = json.load(file)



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
    test = input().strip().casefold()   

    for i in range(len(Belf) -1, -1, -1):
        if Belf[i]["nome"].strip().casefold() == test:
            codCat = Belf[i]["codice_belfiore"]
if usrIT == False:
    print("Inserisci il paese di provenienza")
    test = input().strip().casefold()   

    for i in range(len(Intern) -1, -1, -1):
        if Intern[i]["nome"].strip().casefold() == test:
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

print(tempCF)
