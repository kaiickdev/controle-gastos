valores = []
cancelar = False

while True:
    entrada = input(
        "Digite o valor (ou 'calcular' para finalizar / "
        "'cancelar' para sair): "
    )
    if entrada.strip().lower() == "calcular":
        break

    elif entrada.strip().lower() == "cancelar":
        cancelar = True
        print("Operação cancelada.")
        break

    try:
        valor = float(entrada.replace(",", "."))
        if valor <= 0:
            print("O valor deve ser maior que zero!")
        else:
            valores.append(valor)

    except ValueError:
        print("Valor digitado inválido!")

if not cancelar:

    quantidade = len(valores)

    if quantidade > 0:
        total = sum(valores)
        media = total / quantidade
        maior = max(valores)
        menor = min(valores)

        print("---- Resumo dos Gastos ----")
        print(f"Quantidade: {quantidade}")
        print(f"Total gasto: {total:.2f}")
        print(f"Média de gastos: {media:.2f}")
        print(f"Maior gasto: {maior:.2f}")
        print(f"Menor gasto: {menor:.2f}")
    else:
        print("Nenhum gasto registrado.")