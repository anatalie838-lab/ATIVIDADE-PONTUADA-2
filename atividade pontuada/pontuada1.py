import os

os.system("cls")

# Vetores com dados dos exames
codigos = [1, 2, 3, 4, 5, 6, 7]
nomes = ["Raio-X", "Tomografia", "Mamografia", "Preventivo", "Hemograma", "Endoscopia", "Exame de Sangue"]
precos = [100, 200, 300, 150, 80, 250, 120]

# Listas para armazenar escolhas do usuário
exames_escolhidos = []
nomes_escolhidos = []

total = 0

# Função para mostrar exames
def mostrar_exames():
    print("=== EXAMES DISPONÍVEIS ===")
    for i in range(len(codigos)):
        print(f"{codigos[i]} - {nomes[i]} - R$ {precos[i]}")
    print("0 - Finalizar agendamento\n")

# Loop principal
while True:
    mostrar_exames()
    
    try:
        escolha = int(input("Digite o código do exame: "))
    except ValueError:
        print("Entrada inválida! Digite apenas números.\n")
        continue

    if escolha == 0:
        break

    if escolha in codigos:
        indice = codigos.index(escolha)
        
        exames_escolhidos.append(codigos[indice])
        nomes_escolhidos.append(nomes[indice])
        total += precos[indice]

        print(f"{nomes[indice]} adicionado com sucesso!\n")
    else:
        print("Código inválido! Tente novamente.\n")

# Se nenhum exame foi escolhido
if total == 0:
    print("Nenhum exame foi selecionado.")
else:
    # Escolha da forma de pagamento
    print("\n=== FORMAS DE PAGAMENTO ===")
    print("1 - Convênio (15% de desconto)")
    print("2 - Particular (sem desconto)")
    print("3 - Cartão de crédito (8% de acréscimo)")

    while True:
        opcao = input("Escolha a forma de pagamento: ")

        if opcao == "1":
            forma = "Convênio"
            desconto = total * 0.15
            total_final = total - desconto
            adicional = 0
            break

        elif opcao == "2":
            forma = "Particular"
            desconto = 0
            adicional = 0
            total_final = total
            break

        elif opcao == "3":
            forma = "Cartão de crédito"
            adicional = total * 0.08
            desconto = 0
            total_final = total + adicional
            break

        else:
            print("Opção inválida! Tente novamente.")

    # Resultado final
    print("\n=== RESUMO DO AGENDAMENTO ===")
    print("Exames escolhidos:")

    for i in range(len(exames_escolhidos)):
        print(f"{exames_escolhidos[i]} - {nomes_escolhidos[i]}")

    print(f"\nSubtotal: R$ {total:.2f}")
    print(f"Forma de pagamento: {forma}")

    if desconto > 0:
        print(f"Desconto aplicado: R$ {desconto:.2f}")
    if adicional > 0:
        print(f"Acréscimo aplicado: R$ {adicional:.2f}")

    print(f"Total final: R$ {total_final:.2f}")