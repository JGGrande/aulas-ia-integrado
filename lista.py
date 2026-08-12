aluno_nomes = []

for i in range(10):
    nome_digitado = input(f"Digite o {i + 1} nome: ")
    aluno_nomes.append(nome_digitado)

lista_nova = [
    ["Joao", "Gabriel"],
    ["Joao", "Gabriel"],
    ["Joao", "Gabriel"],
    ["Joao", "Gabriel"],
    ["Joao", "Gabriel"]
]

for nome in lista_nova:
    print(nome, " enviando email de boas vindas...")


