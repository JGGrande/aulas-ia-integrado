# input - captura dados do usuario via terminal
# nome_user = input("Digite seu nome: ") #snake case ola_pessoal_baum
# idade_user = input("Digite sua idade: ")
# # 1 - Não pode ter espaço no nome
# # 2 - Primeiro character tem que ser uma letra
# # 3 - Não pode ser uma palavra reservada 
# idade_somada = int(idade_user) + 100
# # print(nome_user + " vc vai ter " + str(idade_somada) + " Anos em 100 anos, se estiver vivo né...")
# print(f"{nome_user} vc vai ter {idade_somada} anos em 100 anos, se estiver vivo ainda né...")


# ------------------------------------------------------------------------------------------------

# idade = int(input("Digite sua idade: "))
# if idade >= 18:
#     print("Vc é maior de idade, acesso liberado!")
# else:
#     print("Vc é menor de idade!")


# Fazer um sistema em que o usuário informe o nome, idade e cidade e faça uma mensagem customizada
# Se o usuário for menor de idade exiba uma saudação com emojis :D, se não for faça uma saudação normal


nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
cidade = input("Digite sua cidade: ")

# > Maior que
# < Menor que
# >= Maior ou igual
# <= Menor ou igual

if idade < 18:
    print(f"{nome}, de {cidade} chega aqui no meu sistema 😴")
else:
    print(f"{nome} de {cidade} seja muito bem vindo ao sistema.")