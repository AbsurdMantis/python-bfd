import numpy as np

vazio = "[ ]"
tabuleiro = [[vazio for _ in range(8)] for _ in range(8)]

pecas_brancas = ["tor", "cav", "bis", "rai", "rei", "bis", "cav", "tor"]
pecas_pretas = ["tor", "cav", "bis", "rai", "rei", "bis", "cav", "tor"]
peao_branco = "pea"
peao_preto = "pea"

tabuleiro[0] = pecas_pretas
tabuleiro[1] = [peao_preto for _ in range(8)] 

tabuleiro[6] = [peao_branco for _ in range(8)]
tabuleiro[7] = pecas_brancas 

print(np.array(tabuleiro))
    