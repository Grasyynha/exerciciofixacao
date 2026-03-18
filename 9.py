<<<<<<< HEAD
# Leia o preço de um produto e imprima o preço com 10% de desconto.
produto = float(input("Digite o valor do produto: "))
desconto = produto * 0.10  
valorFinal = produto - desconto 
print("O preço do produto é: " , valorFinal)
=======
# Solicite um valor de estoque (int), subtraia as vendas utilizando -= e 
# depois a reposição do estoque utilizando +=, por fim, aplique %= 6. 
estoque = int(input("Digite o valor do estoque: "))
vendas = int(input("Digite o valor de vendas: "))
reposicao = int(input("Digite o valor da reposição: "))
estoque -= vendas
estoque += reposicao
estoque %= 6

print("Estoque final", estoque)
>>>>>>> fd49b9a584fe458b15c12fb916f8aea156fc408f
