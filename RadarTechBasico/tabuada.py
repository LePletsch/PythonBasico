lista = [1,2,3,4,5,6,7,8,9,10]

valor = int(input("Digite um número de 1 a 9: "))

print("----------Tabuada com valor escolhido----------")
for numero in lista:
    print(f"{valor} * {numero} = {valor*numero}")

print("\n----------Tabuada do 1 ao 9----------")
for i in range(1,10):
    print("\n")
    for numero in range(1,11):
        print(f"{i} * {numero} = {i*numero}")