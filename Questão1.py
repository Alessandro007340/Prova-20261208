def calculo(numero):
    return (numero**2) - 3
print("Algoritmo para calcular o triplo do quadrado de um número e subtrair 3 unidades")
print()
n = float(input("Informe o número a ser calculado: "))
calculo(n)
print(f"O resultado do cálculo é {calculo(n)}")