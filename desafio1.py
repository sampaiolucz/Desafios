from os import remove

lits1 = ["Maça", "Banana", "Manga", "Uva"]

lits1[1] = "Morango"
lits1.append("Abacaxi")
lits1.remove("Manga")
del lits1[-1]

for items in lits1:
    print(f"Eu gosto de {items}.")
# print(f" A primeira fruta é: {lits1[0]}\n A ultima fruta é: {lits1[-1]}")
# print(lits1)

"""num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

soma = num1 + num2
sub = num1 - num2
mult = num1 * num2
div = num1 / num2
exp = num1 ** num2

print(f"Results: ", f"sum = {soma}\t", f"sub = {sub}\t", f"mult = {mult}\t", f"div = {div}" f"\texpo = {exp}")
"""

"""name = input("Digite o seu nome: ")
age = int(input("Digite a sua idade: "))

print(f"Olá {name}, você tem {age} anos de idade.")"""

"""num1 = int(input("Digite um numero inteiro: "))
num2 = float(input("Digite o divisor: "))
div = num1 / num2

print(div)"""

"""name = "Lucas Sampaio"
age = 27

print(f"Olá meu nome é {name} e eu tenho {age} anos de idade.")"""

#print("Olá mundo Python!")