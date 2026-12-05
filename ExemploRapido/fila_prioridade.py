#Importar a classe heapq
import heapq

#Criar fila de prioridade
fila_prioritaria = []

#Enfileirar a fila de prioridade com chave e valor - Dicionario
heapq.heappush(fila_prioritaria,(3, "Jovem"))
heapq.heappush(fila_prioritaria,(1, "Gestante"))
heapq.heappush(fila_prioritaria,(2, "Idoso"))

while fila_prioritaria:
    _, item = heapq.heappop(fila_prioritaria)
    print(item)