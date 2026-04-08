
from matematica import * 
from utils import *

while True:
    print('-'*30)
    print("INSIRA A OPERAÇÃO MATEMÁTICA QUE VOCÊ DESEJA FAZER")
    print("[1] - SOMAR\n"
          "[2] - SUBTRAIR\n" \
          "[3] - DIVIDIR\n" \
          "[4] - MULTIPLICAR\n"
          "[5] - FATORAR\n" \
          "[6] - POTENCIALIZAR\n" \
          "[7] - AVERIGUAR PRIMO\n" \
          "[8] - PAR OU IMPAR\n" \
          "[9] - DOBRO\n" \
          "[10] - SAIR\n")
    print('-'*30)
    try:
        menu_escolha = int(input("Escolha a Opção desejada: "))
    except ValueError:
        print("Entrada inválida! Não é um número.")
        continue
    match menu_escolha:
        case 1:
            x = int(input("insira o primeiro número: "))
            y = int(input("insira um segundo número: "))
            print(somar(x, y))
        case 2:
            x = int(input("insira o primeiro número: "))
            y = int(input("insira um segundo número: "))
            print(subtrair(x, y))
        case 3:
            x = int(input("insira o primeiro número: "))
            y = int(input("insira um segundo número: "))
            print(dividir(x, y))
        case 4:
            x = int(input("insira o primeiro número: "))
            y = int(input("insira um segundo número: "))
            print(multiplicar(x, y))
        case 5:
            x = int(input("Insira o primeiro número: "))
            print(f"Resultado: {fatorial(x)}")
        case 6:
            x = int(input("Insira o primeiro número: "))
            y = int(input("insira um segundo número: "))
            print(f"resultado: {potenciacializar(x, y)}")
        case 7:
            x = int(input("Insira o primeiro número: "))
            print(f"resultado: {averiguar_primo(x)}")
        case 8:
            x = int(input("Insira o primeiro número: "))
            print(f"resultado: {par_impar(x)}")
        case 9:
            x = int(input("Insira o primeiro número: "))
            print(f"resultado: {dobrar(x)}")
        case 10:
            print("Fechando Aplicativo")
            time.sleep(2)
            break