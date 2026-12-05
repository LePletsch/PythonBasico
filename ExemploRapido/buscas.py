from collections import deque
import heapq

def obter_vizinhos(labirinto, posicao):
    linha, coluna = posicao
    vizinhos = []
    for dl, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        l, c = linha + dl, coluna + dc
        if 0 <= l < len(labirinto) and 0 <= c < len(labirinto[0]):
            if labirinto[l][c] == 0:
                vizinhos.append((l, c))
    return vizinhos

def reconstruir_caminho(anteriores, destino):
    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = anteriores[atual]
    return caminho[::-1]

def heuristica(atual, destino):
    return abs(atual[0] - destino[0]) + abs(atual[1] - destino[1])

# Cada busca deve retornar (caminho, explorados): duas listas de coordenadas.
# Se não existir caminho, retorne uma lista vazia para caminho.
# explorados deve conter as posições processadas, na ordem da busca.


#Busca em Largura
def bfs(labirinto, inicio, destino):
    fila = deque([inicio])
    anteriores = {inicio: None}
    explorados = []

    while fila:
        #Posição atual - remover para andar, vai para o primeiro
        atual = fila.popleft()

        #Registrar caminho percorrido
        explorados.append(atual)
        if atual == destino:
            #A função de reconstruir pega somente o trajeto certo
            caminho = reconstruir_caminho(anteriores, destino)
            return caminho, explorados

        #Verifica se tem vizinho, ou seja, posição zero na matriz
        for vizinho in obter_vizinhos(labirinto, atual):
            #Verifica se possui vizinho não visitado, se tiver, ele vai andar para ele
            if vizinho not in anteriores:
                anteriores[vizinho] = atual
                fila.append(vizinho)
    return [].explorados

#Busca em Profundidade
def dfs(labirinto, inicio, destino):
    pilha = [inicio]
    anteriores = {inicio: None}
    explorados = []

    while pilha:
        # Posição atual - remover para andar, vai para o última da pilha
        atual = pilha.pop()

        # Registrar caminho percorrido
        explorados.append(atual)

        if atual == destino:
            # A função de reconstruir pega somente o trajeto certo
            caminho = reconstruir_caminho(anteriores, destino)
            return caminho, explorados

        # Verifica se tem vizinho, ou seja, posição zero na matriz
        for vizinho in obter_vizinhos(labirinto, atual):
            # Verifica se possui vizinho não visitado, se tiver, ele vai andar para ele
            if vizinho not in anteriores:
                anteriores[vizinho] = atual
                pilha.append(vizinho)
    return [].explorados


def a_estrela(labirinto, inicio, destino):
    fila = []
    anteriores = {inicio: None}
    explorados = []
    custos = {inicio: 0}

    #Insere a posição inicial
    heapq.heappush(fila, (heuristica(inicio,destino), inicio))

    while fila:
        #Remove a posição com o menor custo
        prioridade, atual = heapq.heappop(fila)

        #Ignora posições que já foram percorridas
        if atual in explorados:
            continue

        # Registrar caminho percorrido
        explorados.append(atual)

        if atual == destino:
            # A função de reconstruir pega somente o trajeto certo
            caminho = reconstruir_caminho(anteriores, destino)
            return caminho, explorados

        # Verifica se tem vizinho, ou seja, posição zero na matriz
        for vizinho in obter_vizinhos(labirinto, atual):
            novo_custo = custos[atual] + 1
            # Verifica se é mais barato
            if vizinho not in custos or novo_custo < custos[atual]:
                custos[vizinho] = novo_custo
                prioridade = novo_custo + heuristica(vizinho, destino)
                anteriores[vizinho] = atual
                heapq.heappush(fila,(prioridade, vizinho))
    return [].explorados