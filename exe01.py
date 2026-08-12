# Crie um sistema que recebe um número do usuário e 
# faça sua tabuada até o 10 (ou dinamico).

numero = float(input("Digite o número para saber a tabuada"))
limite = int(input("Digite o número limite da tabuada"))

for i in range(1, limite + 1):
    print(f"{numero} X {i} = {numero * i}")