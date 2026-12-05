#Criar a pilha - FILO
pilha = []

#Empilhar - adicionar itens na pilha
pilha.append("Carta 1")
pilha.append("Carta 2")
pilha.append("Carta 3")

#Printar o topo da pilha
print(pilha[-1])

#Printar a pilha inteira
while pilha:
    print(pilha.pop())