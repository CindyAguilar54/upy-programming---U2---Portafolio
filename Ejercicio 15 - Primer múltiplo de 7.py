#15 Primer multiplo de 7 entre 1 rango /break y continues/
#Ingrese 2 numeros, A y B. %17, break para parar el codigo.     A y B seran nuestro rango

a = int(input("Ingresa un numero para empezar el rango: "))
b = int(input("Ingresa un numero para finalizar el rango: "))
for n in range(a,b+1):
    if n %7 == 0:
        print("Primer multiplo de 7:", n)
        break
    