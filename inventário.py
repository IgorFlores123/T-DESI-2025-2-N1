def menu():
    while True:
        print("\n-------MENU--------")
        print("Qual Cavalo Você Deseja?")
        print("1. Quarto de Milha ")
        print("2. Puro Sangue Inglês")
        print("3. Puro Sangue Árabe")
        print("4. VERIFICAR ESTOQUE")
        print("5. SAIR")

        opcao = input("Escolha uma opção (1-5): ")

        if opcao == '1':
            quarto_de_milha = int(input("Quantos Cavalos você deseja?: "))
            preço_quarto_de_milha = 30000
            valor_total = preço_quarto_de_milha * quarto_de_milha
            print(f"O Valor da sua compra será: {valor_total}")
        elif opcao == '2':
            puro_sangue_ingles = int(input("Quantos Cavalos você deseja?"))
        elif opcao == '3':
            puro_sangue_arabe = int(input("Quantos Cavalos você deseja?"))
        elif opcao == '4':
            print("\n----- ESTOQUE ATUAL -----")
            print(f"Quarto de Milha: {estoque['quarto_de_milha'][0]} Disponiveis")
            print(f"Preço: R$ {estoque['quarto_de_milha'][1]}")
            print(f"Puro Sangue Inglês: {estoque['puro_sangue_ingles'][0]} Disponiveis")
            print(f"Preço: R$ {estoque['puro_sangue_ingles'][1]}")
            print(f"Puro Sangue Árabe: {estoque['puro_sangue_arabe'][0]} Disponiveis")
            print(f"Preço: R$ {estoque['puro_sangue_arabe'][1]}")

        elif opcao == '5':
            print("Saindo do sistema...")
            break
        else:
            print("opção inválida!")
estoque = {
    "quarto_de_milha": [10, 30000],
    "puro_sangue_ingles": [5, 50000],
    "puro_sangue_arabe": [20, 20000]
}



menu()