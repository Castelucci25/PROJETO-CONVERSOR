# Símbolos usados nas bases (a posição de cada um é o seu valor)
DIGITOS = "0123456789ABCDEF"


def para_decimal(texto, base):
    # converte um número escrito na base informada para decimal
    if texto == "":
        raise ValueError

    total = 0
    for c in texto.upper():
        valor = DIGITOS.index(c)  # caractere desconhecido gera ValueError
        if valor >= base:         # dígito que não existe nessa base
            raise ValueError
        total = total * base + valor
    return total


def de_decimal(n, base):
    # converte um decimal para a base informada (divisões sucessivas)
    resultado = ""
    while True:
        resultado = DIGITOS[n % base] + resultado  # o resto é o próximo dígito
        n //= base
        if n == 0:
            return resultado


def conversor():
    # Dicionário que mapeia a opção escolhida para cada base
    opcoes = {"1": 10, "2": 2, "3": 8, "4": 16, "5": 5}

    # exibe o menu interativo para o usuário
    print("Bases: [1] Decimal [2] Binário [3] Octal [4] Hexadecimal [5] Base 5")
    op = input("Escolha a base (1-5): ")
    val = input("Digite o número: ")

    # captura opção inexistente (KeyError) ou número inválido (ValueError)
    try:
        dec = para_decimal(val, opcoes[op])

        print("\nResultados:")
        print(f"Binário (2): {de_decimal(dec, 2)}")
        print(f"Base 5 (5):  {de_decimal(dec, 5)}")
        print(f"Octal (8):   {de_decimal(dec, 8)}")
        print(f"Decimal (10): {dec}")
        print(f"Hex (16):    {de_decimal(dec, 16)}")

    except (ValueError, KeyError):
        print("Erro: Entrada inválida!")


# chamada da função principal para executar o programa
conversor()
