# 17 triangulo de asteriscos
#Necesitamos una variable n, todos los asteriscos se van a alinear a la izquierda, renglon 1=*, renglon 2=**

n=int(input("Ingresa un numero: "))
for renglon in range(1, n+1):   #Para que nos de inversa seria (n, 0, -1)
    print("*" * renglon)