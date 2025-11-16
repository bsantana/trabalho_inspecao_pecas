# Sistema simples de inspeção e armazenamento de peças

pecas = []
caixas = [[]]  # começa com a primeira caixa
CAPACIDADE_CAIXA = 10

def avaliar_peca(peso, cor, comprimento):
    motivos = []
    if not (95 <= peso <= 105):
        motivos.append("Peso fora do intervalo (95-105g)")
    if cor.lower() not in ["azul", "verde"]:
        motivos.append("Cor inválida (somente azul ou verde)")
    if not (10 <= comprimento <= 20):
        motivos.append("Comprimento fora do intervalo (10-20cm)")
    return motivos

def cadastrar_peca():
    print("--- Cadastro de Peça ---")
    pid = input("ID da peça: ")

    peso = float(input("Peso (g): "))
    cor = input("Cor: ")
    comprimento = float(input("Comprimento (cm): "))

    motivos = avaliar_peca(peso, cor, comprimento)

    if len(motivos) == 0:
        status = "Aprovada"
        if len(caixas[-1]) == CAPACIDADE_CAIXA:
            caixas.append([])
        caixas[-1].append(pid)
    else:
        status = "Reprovada"

    pecas.append({
        "id": pid,
        "peso": peso,
        "cor": cor,
        "comprimento": comprimento,
        "status": status,
        "motivos": motivos
    })

    print(f"Peça {pid} cadastrada como {status}.")

def listar_pecas():
    print("--- Peças Cadastradas ---")
    for p in pecas:
        print(f"- {p['id']} | {p['status']}")
        if p["status"] == "Reprovada":
            for m in p["motivos"]:
                print("   *", m)

def remover_peca():
    print("--- Remover Peça ---")
    pid = input("ID da peça a remover: ")

    global pecas, caixas
    pecas = [p for p in pecas if p["id"] != pid]

    for caixa in caixas:
        if pid in caixa:
            caixa.remove(pid)

    print(f"Peça {pid} removida, se existia.")

def listar_caixas():
    print("--- Caixas ---")
    for i, caixa in enumerate(caixas):
        status = "Fechada" if len(caixa) == CAPACIDADE_CAIXA else "Aberta"
        print(f"Caixa {i+1} ({status}): {caixa}")

def gerar_relatorio():
    print("--- Relatório Final ---")
    aprovadas = [p for p in pecas if p["status"] == "Aprovada"]
    reprovadas = [p for p in pecas if p["status"] == "Reprovada"]

    print("Total de peças aprovadas:", len(aprovadas))
    print("Total de peças reprovadas:", len(reprovadas))

    print("Motivos de reprovação:")
    for p in reprovadas:
        print(f"- {p['id']}:")
        for m in p["motivos"]:
            print("   *", m)

    caixas_usadas = sum(1 for c in caixas if len(c) > 0)
    print("Caixas utilizadas:", caixas_usadas)

def menu():
    while True:
        print("=== Sistema de Inspeção ===")
        print("1. Cadastrar nova peça")
        print("2. Listar peças")
        print("3. Remover peça")
        print("4. Listar caixas")
        print("5. Gerar relatório final")
        print("6. Sair")

        opc = input("Escolha: ")

        if opc == "1":
            cadastrar_peca()
        elif opc == "2":
            listar_pecas()
        elif opc == "3":
            remover_peca()
        elif opc == "4":
            listar_caixas()
        elif opc == "5":
            gerar_relatorio()
        elif opc == "6":
            print("Saindo...")
            break
        else:
            print("Opção inválida.")

menu()
