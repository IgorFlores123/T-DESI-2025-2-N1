 # arquivo : utilitarios.py

def salvar_senha(servico, senha):
    linha = f"{servico}:{senha}\n"
    with open ("cofre.txt", "a") as arquivo:
               arquivo.write(linha)
def listar_senhas():
    try:
        with open ("cofre.txt", "r") as arquivo:
              return arquivo.read()
    except FileNotFoundError:
          return "Nenhuma senha cadastrada ainda."
    
    if __name__ == "__main__":
          print("Testando Salvamento...")
          salvar_senha("TesteApp", "1234")
          print(lstar_senhas())


                                