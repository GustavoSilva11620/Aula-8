numero=float(input("numero 1:"))
soma=0
while numero>=0:
    soma += numero
    numero = float(input("numero 1:"))
    if numero<0:
        print(soma)

