#4.	Faça um Programa que leia um vetor de 10 caracteres, e diga quantas consoantes foram lidas. Imprima as consoantes.
lista_consoantes = []
consoantes_validas = ["b,c,d,f,g,h,j,k,l,m,n,p,q,r,s,t,v,x,w,y,z"]
for i in range(10):
    consoantes = str(input(f'Digite aqui o valor das {i+1}º letras: '))
    lista_consoantes.append(consoantes)
print(lista_consoantes in consoantes_validas)

    







'''Com listas:
Pythonfrutas = ['maçã', 'banana', 'laranja']
print('banana' in frutas)  # True
print('uva' in frutas)     # False



Com strings:
Pythonfrase = "Python é incrível!"
print('Python' in frase)  # True
print('Java' in frase)    # False



Com dicionários (verifica as chaves):
Pythondados = {'nome': 'Ana', 'idade': 25}
print('nome' in dados)    # True
print('endereço' in dados)  # False



Com conjuntos:
Pythonnumeros = {1, 2, 3, 4, 5}
print(3 in numeros)  # True
print(6 in numeros)  # False



Operador not in
O oposto de in é not in, que verifica se o elemento não está presente na sequência:
Pythonvogais = 'aeiou'
print('z' not in vogais)  # True
print('a' not in vogais)  # False

Esse operador é muito útil para simplificar verificações de pertencimento em coleções!'''
