def rendimento(valor, taxa):
    return valor + (valor * taxa)

valor = float(input("Digite o valor para investir: "))

print("1 - Poupança")
print("2 - Tesouro Direto")

opcao = input("Escolha o investimento: ")

match opcao:
    case "1":
        total = rendimento(valor, 0.0617)
        print(f"Depois de 1 ano na Poupança: R$ {total:.2f}")

    case "2":
        total = rendimento(valor, 0.1188)
        print(f"Depois de 1 ano no Tesouro Direto: R$ {total:.2f}")

    case _:
        print("Opção inválida")
        