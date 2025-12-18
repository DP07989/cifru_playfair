import string
import numpy as np
import re

#criptare
def identificare_tabela(caracter):
    for i in range(0, tabela.shape[0]):
        for j in range(0, tabela.shape[1]):
            if tabela[i][j] == caracter:
                return [i,j]

def criptare():

    criptat = ""

    global digrame
    for i in range(0, digrame.shape[0]):

        coord1 = identificare_tabela(digrame[i][0])
        coord2 = identificare_tabela(digrame[i][1])

        if coord1[0] == coord2[0]:
            if coord1[1] != tabela.shape[1] - 1:
                criptat += tabela[coord1[0]][coord1[1] + 1]
            else:
                criptat += tabela[coord1[0]][0]

            if coord2[1] != tabela.shape[1] - 1:
                criptat += tabela[coord2[0]][coord2[1] + 1]
            else:
                criptat += tabela[coord2[0]][0]


        elif coord1[1] == coord2[1]:
            if coord1[0] != tabela.shape[0] - 1:
                criptat += tabela[coord1[0] + 1][coord1[1]]
            else:
                criptat += tabela[0][coord1[1]]

            if coord2[0] != tabela.shape[0] - 1:
                criptat += tabela[coord2[0] + 1][coord2[1]]
            else:
                criptat += tabela[0][coord2[1]]


        else:
            criptat += tabela[coord1[0]][coord2[1]]
            criptat += tabela[coord2[0]][coord1[1]]

    return criptat

def decriptare():

    decriptat = ""

    global digrame
    for i in range(digrame.shape[0]):

        coord1 = identificare_tabela(digrame[i][0])
        coord2 = identificare_tabela(digrame[i][1])

        if coord1[0] == coord2[0]:

            if coord1[1] != 0:
                decriptat += tabela[coord1[0]][coord1[1] - 1]
            else:
                decriptat += tabela[coord1[0]][tabela.shape[1] - 1]

            if coord2[1] != 0:
                decriptat += tabela[coord2[0]][coord2[1] - 1]
            else:
                decriptat += tabela[coord2[0]][tabela.shape[1] - 1]


        elif coord1[1] == coord2[1]:

            if coord1[0] != 0:
                decriptat += tabela[coord1[0] - 1][coord1[1]]
            else:
                decriptat += tabela[tabela.shape[0] - 1][coord1[1]]

            if coord2[0] != 0:
                decriptat += tabela[coord2[0] - 1][coord2[1]]
            else:
                decriptat += tabela[tabela.shape[0] - 1][coord2[1]]

        else:
            decriptat += tabela[coord1[0]][coord2[1]]
            decriptat += tabela[coord2[0]][coord1[1]]

    return decriptat


#se creeaza tabela pentru cifru
tabela = np.empty((25), dtype=str)

#citire cheie
key = input("Cheie: ")

#se pastreaza doar literele
key = re.sub("[^a-zA-Z]","",key)

#se transforma in majuscule
key = key.upper()

key = key.replace("J","I")

#se vor retine literele duplicate in acest set
duplicates = set()

key_copy = key
key = ""

for litera in key_copy:
    if litera not in duplicates:
        key = f"{key}{litera}"
        duplicates.add(litera)

#se genereaza alfabetul:
alfabet = string.ascii_uppercase
alfabet = alfabet.replace("J","")
for duplicate in duplicates:
    alfabet = alfabet.replace(duplicate,"")


#se copiaza caracterele cheii in tabela, dupa se adauga literele alfabetului
key_length = len(key)
alfabet_index = 0
for i,element in enumerate(tabela):
    if key_length>0:
        tabela[i] = key[len(key)-key_length]
        key_length -= 1
    else:
        tabela[i] = alfabet[alfabet_index]
        alfabet_index += 1

#reshape tabela

tabela = tabela.reshape((5,5))
print(tabela)

mesaj = input("Introduceti mesajul:")
#se pastreaza doar literele
mesaj = re.sub("[^a-zA-Z]","",mesaj)
#se transforma in majuscule
mesaj = mesaj.upper()
mesaj = mesaj.replace("J","I")

digrame = np.array(list(mesaj), dtype=str)

for i,letter in enumerate(mesaj):
    digrame[i] = letter

index_digrame = 0
while index_digrame < len(digrame) - 1:

    if digrame[index_digrame] == digrame[index_digrame + 1]:

        if digrame[index_digrame] == "X":
            digrame = np.insert(digrame, index_digrame + 1, "Z")
        else:
            digrame = np.insert(digrame, index_digrame + 1, "X")

        index_digrame += 1

    else:
        index_digrame += 2


if digrame.shape[0]%2 == 1:
    digrame = np.append(digrame, "Z")

digrame = digrame.reshape((-1,2))

print(digrame)

option = input("Criptare = 1, Decriptare = 2:")

if option == "1":
    print(criptare())
elif option == "2":
    print(decriptare())
else:
    print("Input invalid")

print(type(option))