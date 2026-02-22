"""Interface de linha de comando para a calculadora simples."""
from calculadora import add, subtract, multiply, divide, power


def leia_numero(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Entrada inválida. Digite um número.")


def menu():
    print("\nCalculadora simples")
    print("1) Adição")
    print("2) Subtração")
    print("3) Multiplicação")
    print("4) Divisão")
    print("5) Potência")
    print("0) Sair")


def main():
    while True:
        menu()
        escolha = input("Escolha uma opção: ")

        if escolha == "0":
            print("Saindo...")
            break

        if escolha not in {"1", "2", "3", "4", "5"}:
            print("Opção inválida. Tente novamente.")
            continue

        a = leia_numero("Digite o primeiro número: ")
        b = leia_numero("Digite o segundo número: ")

        try:
            if escolha == "1":
                r = add(a, b)
                op = "+"
            elif escolha == "2":
                r = subtract(a, b)
                op = "-"
            elif escolha == "3":
                r = multiply(a, b)
                op = "*"
            elif escolha == "4":
                r = divide(a, b)
                op = "/"
            else:
                r = power(a, b)
                op = "^"

            print(f"Resultado: {a} {op} {b} = {r}")
        except ValueError as e:
            print(f"Erro: {e}")


if __name__ == "__main__":
    main()
