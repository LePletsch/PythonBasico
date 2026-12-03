numero_1 = float(input("Digite um numero: "))
numero_2 = float(input("Digite outro numero: "))
operador = input("Qual será a operação? (+ ou - ou * ou /) ")

#Lógica
resposta = 0
if operador == "+":
    resposta = numero_1 + numero_2
elif operador == "-":
    resposta = numero_1 - numero_2
elif operador == "*":
    resposta = numero_1 * numero_2
elif operador == "/":
    resposta = numero_1 / numero_2
else:
    resposta = "Operação invalida!"

print(f"Resposta: {resposta}")
continua = input("Deseja continuar? (sim/não)").lower()
while continua == "sim":
    numero_1 = resposta
    numero_2 = float(input("Digite o próximo numero: "))
    operador = input("Qual será a operação seguinte? (+ ou - ou * ou /) ")
    if operador == "+":
        resposta = numero_1 + numero_2
    elif operador == "-":
        resposta = numero_1 - numero_2
    elif operador == "*":
        resposta = numero_1 * numero_2
    elif operador == "/":
        resposta = numero_1 / numero_2
    else:
        resposta = "Operação invalida!"

    print(f"Resposta: {resposta}")
    continua = input("Ainda quer continuar? (sim/não)").lower()