# Calculadora simples em Python (console)
# Projeto de aprendizado de Filipe Ferreira Salvador,
# construido com IA como parceira de estudo.

def somar(a, b): return a + b
def subtrair(a, b): return a - b
def multiplicar(a, b): return a * b

def dividir(a, b):
    if b == 0:
        return "Erro: divisao por zero"
    return a / b

operacoes = {"+": somar, "-": subtrair, "*": multiplicar, "/": dividir}

while True:
    op = input("Operacao (+, -, *, /) ou 'sair': ").strip()
    if op == "sair":
        print("Ate logo!")
        break
    if op not in operacoes:
        print("Operacao invalida.")
        continue
    try:
        a = float(input("Primeiro numero: "))
        b = float(input("Segundo numero: "))
    except ValueError:
        print("Digite numeros validos.")
        continue
    print("Resultado:", operacoes[op](a, b))
