# -*- coding: utf-8 -*-

# Solicita dois números ao usuário
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

# Verifica se o primeiro número é par ou ímpar
if num1 % 2 == 0:
    print(f"O número {num1} é par.")
else:
    print(f"O número {num1} é ímpar.")

# Verifica se o segundo número é par ou ímpar
if num2 % 2 == 0:
    print(f"O número {num2} é par.")
else:
    print(f"O número {num2} é ímpar.")

print("Fim do programa.")

