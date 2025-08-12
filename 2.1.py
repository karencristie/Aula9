compras = []
for i in range(3):
    l = float(input(f'Digite o {i+1}º número da lista'))
    compras.append(l)
print(list(reversed(compras)))