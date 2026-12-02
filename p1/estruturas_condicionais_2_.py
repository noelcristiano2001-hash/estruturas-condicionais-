vendas = input("quantas vendas vc fez?")
vendas = int(vendas)

if vendas >= 1500:
        print("parabens, vc bateu a meta ")
        vendas = (vendas + 100)
        print(f"vc recebera o bonus {vendas}")
elif vendas >= 500:
        print("parabens, vc bateu a meta ")
        vendas = (vendas + 50)
        print(f"vc recebera o bonus {vendas}")
else:
        print(f"vc teve um valor de vendas equivalente a {vendas}, voce nao bateu nenhuma meta")


print("texte")
print("texte_2")