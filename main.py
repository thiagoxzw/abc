import random
import math

# dinheiro = 10
# while dinheiro > 0:
#     print("Comprei Algo")
#     dinheiro -= 1
from traceback import print_tb

# dinheiro = 10	estado inicial
# while dinheiro > 0	condição (regra pra continuar)
# print(...)	ação que será repetida
# dinheiro -= 1	atualização (faz o loop parar um dia)

# FOR — A lógica por trás
# 💡 Ideia central
#
# 👉 “Repete um número definido de vezes”
#
# Você já sabe quantas vezes vai rodar.

# for i in range(1, 5):
#     print(i)
#
#     | Parte | Significado |
#     | ------------- | ------------------------------ |
#     | `
#     for ` | inicia repetição |
#         | `i` | contador(variável
#         que
#         muda) |
#         | `range(1, 6)` | sequência
#         de
#         números(1
#         até
#         5) |
#         | `print(i)` | ação
#         repetida |

# n = int(input())
# while n >= 1:
#     print(n)
#     n -= 1

# n = int(input())
# for i in range(1, n + 1):
#     print(i)

# soma = 0
# numero = int(input())
#
# while numero != 0:
#     soma = soma + numero
#     numero = int(input())  # ← ESSA LINHA FALTAVA
#
# print(soma)

#
# for i in range(0, 51):
#     print(i)

# for i in range(200, 99, -1):
#     print(i)

# for i in range(1, 101, 2):
#     print(i)

# for i in range(21):
#     numero = random.randint(1, 50)
#     print(numero)


#
# for i in range(15):
#     n = int(input())
#     raiz = math.sqrt(n)
#     print(raiz)

# maior = menor = int(input())  # primeiro número vira referência
#
# for i in range(9):            # lê os 9 restantes
#     n = int(input())
#     if n > maior:
#         maior = n
#     if n < menor:
#         menor = n
#
# print(maior)
# print(menor)

# n = int(input())
#
# for i in range(1, n + 1):
#     if n % i == 0:
#         print(i)
#
# n = int(input())
# contador = 0
#
# for i in range(1, n + 1):
#     if n % i == 0:
#         contador += 1
#
# if contador == 2:
#     print("primo")
# else:
#     print("não é primo")

# | Expressão    | Significado             |
# | ------------ | ----------------------- |
# | `n % i == 0` | Divisão exata (divisor) |
# | `n % i == 1` | Sobra 1                 |
# | `n % i == 2` | Sobra 2                 |
# | `n % 2 == 1` | Número ímpar            |
# | `n % 2 == 0` | Número par              |

# n = int(input())
# fatorial = math.factorial(n)
# print(fatorial)
#
# for i in range(5):
#     nome = input()
#     nota = float(input())
#
#     if i == 0:  # primeiro aluno vira referência
#         maior_nome = nome
#         maior_nota = nota
#         menor_nome = nome
#         menor_nota = nota
#     else:
#         if nota > maior_nota:
#             maior_nota = nota
#             maior_nome = nome
#         if nota < menor_nota:
#             menor_nota = nota
#             menor_nome = nome
#
# print(f"Maior: {maior_nome}")
# print(f"Menor: {menor_nome}")

