print("Questo programma calcola il codice fiscale dell'utente. Inserisci i seguenti dati e troverò il codice fiscale. (NOTA: PER ALCUNI FATTORI COME OMOCODIA, IL CODICE POTREBBE NON ESSERE DEL TUTTO ESATTO)")

print("nome")
nome = list(input().upper())


for i in range(len(nome) - 1, -1, -1):
    if nome[i] == "A" or nome[i] == "E" or nome[i] == "I" or nome[i] == "O" or nome[i] == "U":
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




print(nome)

