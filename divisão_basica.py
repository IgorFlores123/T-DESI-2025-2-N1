while True:
    try:
        num1= float(input("insira o primeiro número: "))
        num2 = float(input("insira o segundo número: "))
        print(f"A divisão de: {num1} / {num2} resulta em: {num1 / num2}")
        break
    except ValueError:
        print("Insira números por favor")
    except ZeroDivisionError:
        print("não é possivel dividir por zero, por favor insira outro número além de 0")
 