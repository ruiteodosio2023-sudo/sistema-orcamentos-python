import csv
import os

ARQUIVO_CSV = "orcamentos.csv"

if not os.path.exists(ARQUIVO_CSV):
    print("Ficheiro orcamentos.csv ainda nao existe.")
else:
    totais_por_servico = {}
    contagem_por_servico = {}

    with open(ARQUIVO_CSV, mode="r", encoding="utf-8") as f:
        leitor = csv.DictReader(f, delimiter=";")
        for linha in leitor:
            servico = linha["servico"].strip().lower()
            valor = float(linha["total"])

            totais_por_servico[servico] = totais_por_servico.get(servico, 0.0) + valor
            contagem_por_servico[servico] = contagem_por_servico.get(servico, 0) + 1

    print("=== RESUMO POR SERVICO ===")
    for servico, total in totais_por_servico.items():
        qtd = contagem_por_servico.get(servico, 0)
        print(f"{servico}: {qtd} registo(s) | Total: R$ {total:.2f}")
