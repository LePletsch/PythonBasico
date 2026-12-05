#Precisa importar a fila
from collections import deque

#Criar fila - FIFO
fila = deque()

#Enfileirar
fila.append("Pessoa 1")
fila.append("Pessoa 2")
fila.append("Pessoa 3")

#Printar o primeiro da fila
print(fila[0])

#Desenfileirar
while fila:
    print(fila.popleft())
