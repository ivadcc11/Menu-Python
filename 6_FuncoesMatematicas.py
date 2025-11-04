# -*- coding: utf-8 -*-
import os
import math
import random

# Função para calcular a raiz quadrada
def raiz_quadrada():
    num = float(input("Digite um número para calcular a raiz quadrada: "))
    if num < 0:
        print("Número inválido! Não é possível calcular a raiz quadrada de um número negativo.")
    else:
        resultado = math.sqrt(num)
        print(f"A raiz quadrada de {num} é: {resultado}")
    input("Pressione qualquer tecla para continuar...")

# Função para calcular potência
def potencia():
    base = float(input("Digite a base: "))
    expoente = float(input("Digite o expoente: "))
    resultado = math.pow(base, expoente)
    print(f"{base} elevado a {expoente} é: {resultado}")
    input("Pressione qualquer tecla para continuar...")

# Função para gerar número randômico
def numero_aleatorio():
    inicio = int(input("Digite o valor inicial do intervalo: "))
    fim = int(input("Digite o valor final do intervalo: "))
    if inicio > fim:
        print("Intervalo inválido! O valor inicial deve ser menor ou igual ao valor final.")
    else:
        numero = random.randint(inicio, fim)
        print(f"Número aleatório gerado entre {inicio} e {fim}: {numero}")
    input("Pressione qualquer tecla para continuar...")

# Novo módulo de cálculos
def modulo_calculos():
    print("=== Módulo de Cálculos ===")
    try:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        soma = num1 + num2
        subtracao = num1 - num2
        multiplicacao = num1 * num2
        if num2 != 0:
            divisao = num1 / num2
        else:
            divisao = "Impossível dividir por zero"
        potencia = math.pow(num1, num2)

        print("\n=== Resultados ===")
        print(f"Soma: {soma}")
        print(f"Subtração: {subtracao}")
        print(f"Multiplicação: {multiplicacao}")
        print(f"Divisão: {divisao}")
        print(f"Potência: {potencia}")

    except ValueError:
        print("Erro: digite apenas números válidos!")

    input("\nPressione qualquer tecla para continuar...")

# Programa principal com menu
def main():
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print("=== Menu De Operações ===")
        print("1. Raiz Quadrada")
        print("2. Potência")
        print("3. Número Randômico")
        print("4. Módulo de Cálculos")
        print("5. Sair")

        opcao = input("Escolha uma opção (1-5): ")

        if opcao == '1':
            raiz_quadrada()
        elif opcao == '2':
            potencia()
        elif opcao == '3':
            numero_aleatorio()
        elif opcao == '4':
            modulo_calculos()
        elif opcao == '5':
            print("Encerrando o programa. Até mais!")
            break
        else:
            print("Opção inválida! Tente novamente.")
            input("Pressione qualquer tecla para continuar...")

# Executa o programa
if __name__ == "__main__":
    main()
