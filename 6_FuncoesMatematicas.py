#-*- codingg: utf-8 -*-
import os
import math
import random

# Função para calcular a raiz quadradada
def raiz_quadrada():
    num = float(input("Digite um número para calcular a raiz quadrada: "))
    if num < 0:
        print("Número inválido! Não é possível calcular a raiz quadrada de um número negativo.")    
    else:
        resultado = math.sqrt(num)
        print(f"A raiz quadrada de {num} é: {resultado}")
        input("Pressione qualquer tecla para continuar...")
    
    #Função para calcular potência
def potencia():
        base = float(input("Digite a base: "))
        expoente = float(input("Digite o expoente: "))
        resultado = math.pow(base, expoente)
        print(f"{base} elevado a {expoente} é: {resultado}")
        input("Pressione qualquer tecla para continuar...")

        # Função para gerar nùmero randômico
def numero_aleatorio():
            inicio = int(input("Digite o valor inicial do intervalo: "))
            fim = int(input("Digite o valor final do intervalo: "))
            if inicio > fim:
                print("Intervalo inválido! O valor inicial deve ser menor ou igual ao valor final.")
            else:
                numero = random.randint(inicio, fim)
                print(f"Número aleatório gerado entre {inicio} e {fim}: {numero}")
                input("Pressione qualquer tecla para continuar...")

                # Programa principal com menu
def main():
                    while True:
                        os.system("cls")
                        print("=== Menu De Operações ===")
                        print("1. Raiz Quadrada")
                        print("2. Potência")
                        print("3. Número Randômico")
                        print("4. Sair")

                        opcao = input("Escolha uma opção (1-4): ")

                        if opcao == '1':
                            raiz_quadrada()
                        elif opcao == '2': #elseif opcao == '2':
                            potencia()
                        elif opcao == '3':
                            numero_aleatorio()
                        elif opcao == '4':
                            print("Encerrando o programa. Até mais!")
                            break
                        else:
                            print("Opção inválida! Tente novamente.")                        
# Executa o programa
if __name__ == "__main__":
    main()
