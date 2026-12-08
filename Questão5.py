print("Algoritmo para mostrar a maior, a menor e a média de alturas presentes em um arquivo")
print()
alturas = []
cont = 0
with open("hw_25000.csv", "r") as arquivo:
    for i in arquivo:
        dados = i.split()
        altura = float(dados[1])
        alturas.append(altura)
        cont += 1
menor = min(alturas)*0.0254
maior = max(alturas)*0.0254
media = (sum(alturas)/cont)*0.0254
print(f"A menor altura presente no arquivo é {menor:.2f} metros")
print(f"A maior altura presente no arquivo é {maior:.2f} metros")
print(f"A media das alturas presentes no arquivo é {media:.2f}")