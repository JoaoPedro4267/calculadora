# Calculadora simples

print("===== Calculadora =====")
print("1 - Soma")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")

op = int(input("Escolha uma opção: "))

numero_1 = float(input("Digite o primeiro número: "))
numero_2 = float(input("Digite o segundo número: "))

if op == 1:
    resultado = numero_1 + numero_2
    print("Resultado da soma:", resultado)

elif op == 2:
    resultado = numero_1 - numero_2
    print("Resultado da subtração:", resultado)

elif op == 3:
    resultado = numero_1 * numero_2
    print("Resultado da multiplicação:", resultado)

elif op == 4:
    if numero_2 != 0:
        resultado = numero_1 / numero_2
        print("Resultado da divisão:", resultado)
    else:
        print("Erro: divisão por zero")

else:
    print("Opção inválida")