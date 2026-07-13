#13 suma de numeros de pares
#suma numeros pares hasta la numero N

n = int(input("Ingresa un numero: ")) #30 - 30 porque siempre cuenta desde el 0, quita un lugar por eso poner + 1 en range
res = 0
for i in range(2,n + 1,2):
    res = res + i
print("Suma de pares", res)