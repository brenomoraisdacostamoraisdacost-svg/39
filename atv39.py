
valor = float(input("Digite o valor da compra:"))
metodo = str(input("Digite o método de entrega (retirada ou entrega): "))
if metodo == "Entrega" and valor < 50:
    print(f"Valor a pagar será de: {valor+10}")
else:
    print(f"Valor a pagar será de: {valor}")    