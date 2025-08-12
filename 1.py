#Faça um Programa que leia um vetor de 5 números inteiros e mostre-os.
numeros = []
#varrer a lista para cinco numeros
for i in range(5):
    l = int(input(f'Digite o {i+1}º número da lista'))
    #gravando o numero na lista
    numeros.append(l)
#imprimir o conteúdo da lista
for i in range(5):
    print(f'posição->{i+1} na lista, tem o conteudo: {numeros[i]} ')
