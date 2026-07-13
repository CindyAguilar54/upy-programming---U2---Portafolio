#16 Suma de numeros positivos

num = [5, 10, -50, 70, -6, -5, -8]  #Corchetes listas, llaves diccionarios
t = 0
for n in num:
    if n <0:
        continue
    t = t + n
print("Total: ",t)
