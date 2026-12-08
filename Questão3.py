print("Algoritmo para solicitar 12 números e ordenar em ordem crescente")
print()
l = []
for i in range(12): 
    n = float(input(f"Informe o {i+1}° valor: "))
    l.append(n)
l.sort()
l.remove(l[0])
l.remove(l[10])
print(f"A lista ordenada e desconsiderando o primeiro e o último valores é: {l}")