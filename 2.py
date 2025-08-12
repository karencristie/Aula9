#Faça um Programa que leia um vetor de 10 números reais e mostre-os na ordem inversa.
numeros = []
#varrer a lista para cinco numeros
for i in range(10):
    l = float(input(f'Digite o {i+1}º número da lista'))

    #gravando o numero na lista
    numeros.append(l)

#mostrar na ordem inversa
numeros.reverse()

#imprimir o conteúdo da lista
for i in range(10):
     print(f'posição->{i+1} na lista, tem o conteudo: {numeros[i]} ')