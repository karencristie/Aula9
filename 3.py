#Faça um Programa que leia 4 notas, mostre as notas e a média na tela.
notas = []
soma = media = 0
for i in range(4):
    nota = float(input(f'Digite o {i+1}ª nota'))
    notas.append(nota)
    soma += nota
media = soma/len(notas)
print(print(f'A média é: {media} '))