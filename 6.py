#Faça um Programa que peça as quatro notas de 10 alunos, calcule e armazene num vetor a média de cada aluno, imprima o número de alunos com média maior ou igual a 7.0.
vetormedia =[]
soma = 0
for i in range(3): #pegar os 3 alunos
    for j in range(4): #pegar a nota dos 4 alunos
        nota = float(input(f'Digite a {j+1} nota do {i+1} aluno'))
        soma = soma+nota
        media = soma/4
        vetormedia.append(media) 
        soma=0

