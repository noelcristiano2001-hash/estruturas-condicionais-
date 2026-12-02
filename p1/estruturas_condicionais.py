# estruturas condicionais 

# operadores
# .lógicos (e/ou)
# .comparadores(>,<,=,!=,>=,<=)

vendas = input("quantos reais de vendas vc fez?")
vendas = int(vendas)

if vendas >= 500:
    print(f"parabens, vc bateu a meta de {vendas}")
    vendas = (vendas + 50)
    print(f"com o bonus seu pagamento fica  {vendas}")
else:
    print("vc nao cumpriu a meta de 500 reais, vc nao recebera o bonus")

print ("agora volte ao trabalho")