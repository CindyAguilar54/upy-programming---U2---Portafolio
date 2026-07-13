#18 cuadricula de multiplicacion
#Lee un #, se imprime una cuadricula #*#, un numero que contendra una fila y una columna

n = int(input("Ingresa un numero: "))
for r in range(1,n+1):
    l = ""
    for c in range(1,n+1):
        l = l + str(r*c) + "\t"  #Sirve para brincar la linea
    print(l)