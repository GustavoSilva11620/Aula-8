num1=int(input("inicio:"))
num2=int(input("fim :"))

numeros=int(input("1-Pares 2-Impares\n"))

if numeros==1:
    print("Numeros pares")

if numeros==2:
    print("numeros impares")

for x in range(num1,num2+1): #o ultimo numero nao pertence mas ko primeoiro sim
    if numeros ==1:
        if x % 2 ==0:
            print(x)
    if numeros ==2:
        if x % 2 ==1:
            print(x)