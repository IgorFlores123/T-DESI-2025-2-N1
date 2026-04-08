import utilitarios

def iniciar_sistema():
    print("---GERENCIADOR DE SENHARS---")
    opcao = input("Digite 1 para salvar ou 2 para listar: ")

    if opcao == "1":
        servico = input("nome do serviço: ")
        senha = input("Digite a senha: ")
        utilitarios.salvar_senha(servico, senha)
        print("Salvo com sucesso!")
    elif opcao == "2":
        print("---SUAS SENHAS---")
        print(utilitarios.listar_senhas)
    else:
        print("opção inválida.")

if __name__ == "__main__":
     iniciar_sistema()