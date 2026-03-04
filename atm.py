import os
import time


Saldo_atual = 1000
Limite_diario = 1000

while True:
    print('-'*30)
    print("[1] - VER SALDO\n"
          "[2] - DEPOSITAR\n" \
          "[3] - SACAR\n" \
          "[4] - SAIR")
    print('-'*30)
    try:
        menu_escolha = int(input("Escolha a Opção desejada: "))
    except ValueError:
        print("Entrada inválida! Não é um número.")
        continue
    match menu_escolha:
        case 1:
            os.system("cls")
            print(F"este é o seu saldo: {Saldo_atual}")
            input("pressione ENTER para voltar")

        case 2:
            os.system("cls")
            try:
                deposito= float(input("Quanto Dinheiro Você deseja Depositar?\n"))
            except ValueError:
                print("Entrada inválida! Não é um número.")
                continue
            if deposito <= 0:
                os.system("cls")
                print("DEPÓSITO INVÁLIDO, POR FAVOR INSIRA UM VALOR VÁLIDO (números maiores que 0!)")
            else:
                Saldo_atual += deposito
                print("Depósito Realizado!")
                input("pressione ENTER para voltar")
        
        case 3:
            os.system("cls")
            try:
                saque = float(input("Quanto desejas sacar?\n"))
            except ValueError:
                print("Entrada inválida! Não é um número.")
                continue

            if saque > Saldo_atual or saque > Limite_diario:
                print("Você não possui este valor, Tente Denovo")
                time.sleep(2)
                os.system("cls")
                continue
            elif saque <= 0:
                print("Valor Indisponível, por favor insira um valor válido")
                time.sleep(2)
                os.system("cls")
                continue

            else:
                Saldo_atual -= saque
                print (f"seu saque De R${saque:.2f} foi Concluído")
                time.sleep(2)
                os.system("cls")
                continue

        case 4:
            print("Fechando Aplicativo")
            time.sleep(2)
            break
