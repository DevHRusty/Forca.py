
import random

palavras = ["tecnologia","inovação","computador","ti","algoritmos","interface","firmware","metaverso","ia","criptografia"]
palavra = random.choice(palavras)
letras_usuario = []
chances = 7
erros = 0
ganhou = False

estagios = [
"""
  _____
 |     |
 |     
 |    
 |    
 |
_|_
""",
"""
  _____
 |     |
 |     O
 |    
 |    
 |
_|_
""",
"""
  _____
 |     |
 |     O
 |     |
 |    
 |
_|_
""",
"""
  _____
 |     |
 |     O
 |    /|
 |    
 |
_|_
""",
"""
  _____
 |     |
 |     O
 |    /|\\
 |    
 |
_|_
""",
"""
  _____
 |     |
 |     O
 |    /|\\
 |    /
 |
_|_
""",
"""
  _____
 |     |
 |     O
 |    /|\\
 |    / \\
 |
_|_
"""
]

while True:
    for letra in palavra:
        if letra.lower() in letras_usuario:
            print(letra, end=" ")
        else:
            print("_", end=" ")
    print()
    print(f"Você tem {chances} chances")
    print(estagios[erros])
    tentativa = input("Escolha uma letra para adivinhar: ")
    if tentativa.lower() in letras_usuario:
        print("Essa letra já foi usada!")
    else:
        letras_usuario.append(tentativa.lower())
        if tentativa.lower() not in palavra.lower():
            erros += 1
            chances -= 1
    ganhou = True
    for letra in palavra:
        if letra.lower() not in letras_usuario:
            ganhou = False
    if chances == 0 or ganhou:
        break
if ganhou:
    print(f"Parabéns, você ganhou! A palavra era: {palavra}")
else:
    print(f"Você perdeu! A palavra era: {palavra}")
