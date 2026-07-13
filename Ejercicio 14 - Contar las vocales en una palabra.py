#14 contar vocales dentro de una palabra

palabra = input("Ingresa una palabra:")
contar = 0
for  i in palabra.lower():  #.lower(): es para que leer las letras en mayuscula o minuscula
    if i in "aeiou":
        contar = contar + 1
print("Contiene tantas vocales: ", contar)
