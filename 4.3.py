vogais = ['a','e','i','o','u']
consoantes = []

for i in range(10):
    v = (input(f'Digite as consoantes: ')).lower()

    if len(v) == 1 and v.isalpha() and v not in vogais:
     consoantes.append(v)
     
print('----------')

print('A quantidade de consoantes é igual a: ',len(consoantes))


-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
vetor = []

for i in range(10):
    letra = input(f'digite o {i+1}° caracteres:> ').lower()
    vetor.append(letra)

vogais = ['a', 'e', 'i', 'o', 'u']

consoantes = [letra for letra in vetor if letra and letra not in vogais]

print(f'quantidade de cosoantes: {len(consoantes)}')
print(f'consoantes lidas: {consoantes}')
