# -*- coding: utf-8 -*-

# Programa: Multiplicador Interativo
import os

while True:
    os.system("cls")
    print("=== Multiplicador Interativo ===")
    num1 = float(input("Digite o primeiro número (ou 'sair' para encerrar): "))
    num2 = float(input("Digite o segundo número: "))
    # Calcula o produto (produto) dos dois números
    resultado = num1 * num2

    # Exibe o resultado
    print(f"O produto de {num1} e {num2} é: {resultado}")
    
    # Pergunta ao usuário se deseja continuar ou sair
    continuar = input("Deseja realizar outra multiplicação? (s/n): ").strip().lower()

    # Se o usuário digitar 'n', encerra o loop
    if continuar == 's':
        if continuar != 's':
            print("Encerrando o programa. Até mais!")
            break

print("-"*40) # Separador visual