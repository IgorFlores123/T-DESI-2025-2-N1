empresas = []
nome = "Cadastro de Empresas"

def exibir_banner():
    print(f"***************************\n{nome}\n***************************\n")
exibir_banner()


for i in range (3):
    titulo_empresa = str(input(f"insira o nome da {i+1}ª Empresa: "))
    empresas.append(titulo_empresa)

print("\n empresas cadastradas")
for empresa in empresas:
    print("*" * 10, empresa, "*" * 10)


