print("Questo programma calcola il codice fiscale dell'utente. Inserisci i seguenti dati e troverò il codice fiscale. (NOTA: PER ALCUNI FATTORI COME OMOCODIA, IL CODICE POTREBBE NON ESSERE DEL TUTTO ESATTO)")

print("nome")
nome = list(input().upper())

print("cognome")
cogn = list(input().upper())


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



print(nome)

print(cogn)
