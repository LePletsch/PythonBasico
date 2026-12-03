#Formas de imprimir váriavel
nome = "Leticia"
precisou_sub = False  #Em python apenas Snake_case
print("Meu nome é",nome)
print(f"Meu nome é {nome} e precisei de sub? {precisou_sub}")

#Input, if, lista

nome_completo = input("Digite seu nome completo: ")
idade = int(input("Digite sua idade: "))
altura = float(input("Digite sua altura: "))
peso = float(input("Digite seu peso: "))
imc = peso / (altura ** 2)
cidade = input("Digite sua cidade: ")
possui_cnh = input("Possui CNH? ").lower()
resposta = ["sim", "tenho", "aham", "uhum", "possuo", "verdade", "concordo"]

if resposta.__contains__(possui_cnh):
    possui_cnh = True
else:
    possui_cnh = False

print(f"Nome: {nome_completo}, altura: {altura}, peso: {peso}, imc: {imc}, cidade: {cidade}, idade: {idade}, possui_cnh: {possui_cnh}")

if imc < 18.5:
    print("Abaixo do peso") #Cuidar com a indentação
elif imc >= 18.5 and imc <= 24.9:
    print("Peso normal")
elif imc <= 29.9:
    print("Sobrepeso")
elif imc <= 34.9:
    print("Obesidade 1")
elif imc <= 39.9:
    print("Obesidade 2")
else:
    print("Obesidade 3")

#Dicionario
#chave:valor
#chave identifica e valor contém o valor da chave
pessoa = {
    "nome": "Leticia",
    "idade": idade,
    "altura": altura,
    "peso": peso,
    "cidade": cidade,
    "imc": imc,
    "possui_cnh": possui_cnh
}

#precisa declarar a chave para percorrer os valores, se não percorre apenas a chave ou utiliza _
for chave, valor in pessoa.items():
    print(f"{chave}: {valor}")

for _, valor in pessoa.items():
    print(f"Valor: {valor}")

