def potenciacializar (a, b):
    return a ** b
def dobrar (a):
    return (a * 2)
def fatorial (a):
    fat = 1

    for c in range (a):
        fat*= (c+1)
    return fat
def par_impar(a):
    if a % 2 == 0:
     return 'PAR'
    else:
       return 'IMPAR'
def averiguar_primo(a):
   for c in range(a):
      if c <= 1:
         continue
      else:
         if a % c != 0:
            return 'É PRIMO'

         return 'NÃO É PRIMO'
   
