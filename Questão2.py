print("Algoritmo para calcular o valor final de uma compra")
print()
valor = float(input("Informe o valor da compra: "))
forma = str(input("Informe a forma de pagamento, á vista (V) ou parcelado (P): ")).upper()
if forma == "V":
    metodo = str(input("Informe se o pagamento será á vista no dinheiro (D), pix (P) ou no cartão (C): ")).upper()
    if metodo == "D" or metodo == "P":
            valor_f = valor - (valor*(10/100))
    elif metodo == "C":
            valor_f = valor - valor*(5/100)
    else:
            print("Informe um método de pagamento válido.")
elif forma == "P":
    parcelas = int(input("Informe em quantas vezes será parcelado: "))
    if parcelas <= 3:
            valor_f = valor
    elif parcelas > 3:
           valor_f = valor + valor*(15/100)
else:
    print("Informe uma forma de pagamento válida.")
print(f"O valor final a ser pago considerando a forma de pagamento é {valor_f:.2f}")