vetor = []
total = 0

for i in range(10):
    letra = input("Digite 10 letras")
    vetor.append(letra)
    if letra.isalpha() and letra not in 'aeiou':
        total +=1
    print(f'Letra {vetor[i]}')
print(f'Foi Informdo {total} consoantes')
