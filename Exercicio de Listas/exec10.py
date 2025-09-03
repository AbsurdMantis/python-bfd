import os

notas = []
num_alunos = 2
num_notas = 3

for x in range(num_alunos):
    nota_aluno = []
    for y in range(num_notas):
        while True:
            try:
                nota = float(input(f"Insira a {y+1} eira nota \n"))
                nota_aluno.append(nota)
                break
            except:
                print("Input inválido, tente novamente")
    notas.append(nota_aluno)

for i, notas_aluno in enumerate(notas): 
    print(f"A média do Aluno {i+1} é: {sum(notas_aluno) / len(notas_aluno)}")



