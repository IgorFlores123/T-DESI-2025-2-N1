#sistema: hospitalar

#váriaveis utilizadas no "hospital"

class diagnostico:
    def __init__(self,nome, alergias, doencas_hereditarias, sintomas):
        self.nome = nome
        self.alergias = alergias
        self.doencas_hereditarias = doencas_hereditarias
        self.sintomas = sintomas

triagem = diagnostico("Igor", "tomate", "miosite (autoimune) e angiodema hereditário", "garganta trancando")
print("SISTEMA INTERESSANTE SOBRE HOSPITAIS")   
print(triagem.nome)
print(triagem.alergias)
print(triagem.doencas_hereditarias)
print(triagem.sintomas) 