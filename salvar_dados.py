anotacao = input('digite uma anotação: \n')
# Escrevendo no arquivo (Modo 'a' - append / adicionar)
with open("anotação.txt", "a") as arquivo:
    arquivo.write(anotacao + '\n')
    print("anotação gravado com sucesso!")
# Lendo o arquivo (Modo 'r' - read / ler)
with open("anotação.txt", "r") as arquivo:
    conteudo = arquivo.read()
print(f"Anotação Recuperada: {conteudo}")

