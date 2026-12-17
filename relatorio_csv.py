import csv
import os

ARQUIVO_CSV = "orcamentos.csv"

if not os.path.exists(ARQUIVO_CSV):
    print("Ficheiro orcamentos.csv ainda nao existe.")
else:
    filtro_cliente = input("Filtrar por cliente (ou Enter para todos): ").strip().lower()
    filtro_servico = input("Filtrar por servico (ou Enter para todos): ").strip().lower()

    total_filtrado = 0.0
    linhas_encontradas = 0

    with open(ARQUIVO_CSV, mode="r", encoding="utf-8") as f:
        leitor = csv.DictReader(f, delimiter=";")
        for linha in leitor:
            cliente_csv = linha["cliente"].strip().lower()
            servico_csv = linha["servico"].strip().lower()

            if filtro_cliente and filtro_cliente not in cliente_csv:
                continue
            if filtro_servico and filtro_servico != servico_csv:
                continue

            linhas_encontradas += 1
            valor = float(linha["total"])
            total_filtrado += valor
            print(f"{linha['cliente']} | {linha['servico']} | Qtd: {linha['quantidade']} | Total: R$ {valor:.2f}")

    print(f"\nRegistos encontrados: {linhas_encontradas}")
    print(f"Total filtrado: R$ {total_filtrado:.2f}")
