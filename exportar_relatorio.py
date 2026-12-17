import csv
import os

ARQUIVO_CSV = "orcamentos.csv"
ARQUIVO_TXT = "relatorio_filtrado.txt"

if not os.path.exists(ARQUIVO_CSV):
    print("Ficheiro orcamentos.csv ainda nao existe.")
else:
    filtro_cliente = input("Filtrar por cliente (ou Enter para todos): ").strip().lower()
    filtro_servico = input("Filtrar por servico (ou Enter para todos): ").strip().lower()

    linhas_saida = []
    total_filtrado = 0.0

    with open(ARQUIVO_CSV, mode="r", encoding="utf-8") as f:
        leitor = csv.DictReader(f, delimiter=";")
        for linha in leitor:
            cliente = linha["cliente"].strip()
            servico = linha["servico"].strip().lower()
            quantidade = linha["quantidade"].strip()
            valor = float(linha["total"])

            if filtro_cliente and filtro_cliente not in cliente.lower():
                continue
            if filtro_servico and filtro_servico != servico:
                continue

            total_filtrado += valor
            linhas_saida.append(f"{cliente} | {servico} | Qtd: {quantidade} | Total: R$ {valor:.2f}")

    with open(ARQUIVO_TXT, mode="w", encoding="utf-8") as saida:
        saida.write("=== RELATORIO DE ORCAMENTOS ===\n")
        for item in linhas_saida:
            saida.write(item + "\n")
        saida.write(f"\nTotal de registos: {len(linhas_saida)}\n")
        saida.write(f"Total filtrado: R$ {total_filtrado:.2f}\n")

    print(f"\nRelatorio gravado em {ARQUIVO_TXT} ({len(linhas_saida)} registos | R$ {total_filtrado:.2f}).")
