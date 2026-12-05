import tkinter as tk
from tkinter import ttk, messagebox
from time import perf_counter
from buscas import bfs, dfs, a_estrela

LABIRINTO = [
    [0, 0, 0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0, 1, 0],
    [0, 1, 0, 0, 0, 1, 0],
    [0, 1, 1, 1, 0, 1, 0],
    [0, 0, 0, 1, 0, 0, 0],
    [0, 1, 0, 0, 0, 1, 0],
    [0, 0, 0, 1, 0, 0, 0],
]
INICIO = (0, 0)
DESTINO = (6, 6)
TAMANHO = 56
CORES = {"livre": "#f1f5f9", "parede": "#334155", "inicio": "#2563eb",
         "destino": "#dc2626", "explorado": "#93c5fd", "caminho": "#22c55e"}

def main():
    janela = tk.Tk()
    janela.title("Laboratório de algoritmos de busca")
    janela.resizable(False, False)
    painel = ttk.Frame(janela, padding=16)
    painel.pack()
    ttk.Label(painel, text="Encontre a saída do labirinto", font=("Arial", 18, "bold")).pack(pady=(0, 12))
    controles = ttk.Frame(painel)
    controles.pack(fill="x")
    canvas = tk.Canvas(painel, width=len(LABIRINTO[0])*TAMANHO,
                       height=len(LABIRINTO)*TAMANHO, highlightthickness=0)
    canvas.pack(pady=12)
    legenda = ttk.Frame(painel)
    legenda.pack()
    for chave, texto in [("inicio", "Início"), ("destino", "Destino"),
                         ("parede", "Parede"), ("explorado", "Explorado"), ("caminho", "Caminho")]:
        tk.Label(legenda, text=texto, bg=CORES[chave],
                 fg="white" if chave in ("inicio", "destino", "parede") else "#172033", padx=6, pady=4).pack(side="left", padx=2)
    status = tk.StringVar(value="Selecione um algoritmo.")
    ttk.Label(painel, textvariable=status, wraplength=400).pack(pady=12)
    velocidade = tk.IntVar(value=120)
    ttk.Label(painel, text="Intervalo da animação (ms)").pack()
    ttk.Scale(painel, from_=20, to=500, variable=velocidade, orient="horizontal").pack(fill="x")
    celulas = {}
    tarefa = None

    def desenhar():
        canvas.delete("all")
        celulas.clear()
        for l, linha in enumerate(LABIRINTO):
            for c, valor in enumerate(linha):
                p = (l, c)
                tipo = "inicio" if p == INICIO else "destino" if p == DESTINO else "parede" if valor else "livre"
                x, y = c*TAMANHO, l*TAMANHO
                celulas[p] = canvas.create_rectangle(x+1, y+1, x+TAMANHO-1, y+TAMANHO-1, fill=CORES[tipo], outline="")
                if p in (INICIO, DESTINO):
                    canvas.create_text(x+TAMANHO/2, y+TAMANHO/2, text="I" if p == INICIO else "D", fill="white", font=("Arial", 18, "bold"))

    def limpar():
        nonlocal tarefa
        if tarefa is not None:
            janela.after_cancel(tarefa)
            tarefa = None
        desenhar()
        status.set("Selecione um algoritmo.")

    def executar(nome, busca):
        nonlocal tarefa
        limpar()
        try:
            t = perf_counter()
            caminho, explorados = busca([linha[:] for linha in LABIRINTO], INICIO, DESTINO)
            ms = (perf_counter()-t)*1000
            caminho, explorados = list(caminho), list(explorados)
            for p in caminho + explorados:
                if not isinstance(p, tuple) or p not in celulas or LABIRINTO[p[0]][p[1]] != 0:
                    raise ValueError("Retorne apenas coordenadas válidas (linha, coluna).")
            if caminho and (caminho[0] != INICIO or caminho[-1] != DESTINO or any(abs(a[0]-b[0])+abs(a[1]-b[1]) != 1 for a,b in zip(caminho,caminho[1:]))):
                raise ValueError("O caminho deve ligar início e destino com movimentos válidos.")
        except Exception as erro:
            messagebox.showerror("Busca", str(erro))
            return
        etapas = [(p, "explorado") for p in explorados] + [(p, "caminho") for p in caminho]
        def animar(i=0):
            nonlocal tarefa
            tarefa = None
            if i == len(etapas):
                resultado = f"{len(caminho)-1} movimentos" if caminho else "Nenhum caminho encontrado"
                status.set(f"{nome} | {resultado} | {len(explorados)} posições processadas | {ms:.3f} ms")
                return
            p, tipo = etapas[i]
            if p not in (INICIO, DESTINO):
                canvas.itemconfigure(celulas[p], fill=CORES[tipo])
            status.set(f"{nome} — {'Explorando' if tipo == 'explorado' else 'Exibindo caminho'}...")
            tarefa = janela.after(int(velocidade.get()), lambda: animar(i+1))
        animar()

    for nome, busca in [("BFS", bfs), ("DFS", dfs), ("A*", a_estrela)]:
        ttk.Button(controles, text=nome, command=lambda n=nome, b=busca: executar(n,b)).pack(side="left", expand=True, fill="x", padx=2)
    ttk.Button(controles, text="Limpar", command=limpar).pack(side="left", expand=True, fill="x", padx=2)
    desenhar()
    janela.mainloop()

if __name__ == "__main__":
    main()