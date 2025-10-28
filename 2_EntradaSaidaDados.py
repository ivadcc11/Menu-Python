# -*- coding: utf-8 -*-

# Solicita dois números ao usuário
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: ")) 

# Calcula a soma dos dois números
soma = num1 + num2

# Exibe o resultado
print(f"A soma de {num1} e {num2} é {soma}".format(num1, num2, soma))