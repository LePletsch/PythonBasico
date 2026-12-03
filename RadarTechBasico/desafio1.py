balde_azul = "vermelha"
balde_vermelho = "azul"
balde_branco = ""

print("------------------- Cores Trocadas ---------------------")
print(f"Balde azul: {balde_azul}")
print(f"Balde vermelho: {balde_vermelho}")

# #Troque as cores para o balde certo

balde_branco = balde_azul
balde_azul = balde_vermelho
balde_vermelho = balde_branco

print("------------------- Desafio Resolvido com Balde Extra ---------------------")
print(f"Balde azul: {balde_azul}")
print(f"Balde vermelho: {balde_vermelho}")

#Troque as cores sem usar balde branco

balde_azul, balde_vermelho = (balde_vermelho, balde_azul)

print("------------------- Desafio Resolvido sem Balde Extra ---------------------")
print(f"Balde azul: {balde_azul}")
print(f"Balde vermelho: {balde_vermelho}")