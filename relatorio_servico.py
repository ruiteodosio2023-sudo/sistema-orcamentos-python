import csv
import os

ARQUIVO_CSV = "orcamentos.csv"
ARQUIVO_SAIDA = "relatorio_servicos.txt"

if not os.path.exists(ARQUIVO_CSV):
    print("Ficheiro orcamentos.csv nao encontrado. Crie pelo menos um orcamento primeiro.")
else:
    resumo = {}
    total_geral = 0.0

    with open(ARQUIVO_CSV, mode="r", encoding="utf-8") as f:
        leitor = csv.DictReader(f, delimiter=";")
        for linha in leitor:
            servico = linha.get("servico", "").strip().lower()
            if not servico:
                continue

            try:
                qtd = float(linha.get("quantidade", 0))
                valor_total = float(linha.get("total", 0))
            except ValueError:
                continue

            if servico not in resumo:
                resumo[servico] = {
                    "registos": 0,
                    "quantidade": 0.0,
                    "total": 0.0,
                }

            resumo[servico]["registos"] += 1
            resumo[servico]["quantidade"] += qtd
            resumo[servico]["total"] += valor_total
            total_geral += valor_total

    if not resumo:
        print("Nenhum dado valido encontrado em orcamentos.csv.")
    else:
        linhas_relatorio = [
            "RESUMO POR TIPO DE SERVICO",
            "=" * 40,
        ]

        print("\n--- RESUMO POR TIPO DE SERVICO ---")
        for servico, dados in sorted(resumo.items(), key=lambda item: item[1]["total"], reverse=True):
            texto = (
                f"Servico: {servico} | "
                f"Registos: {dados['registos']} | "
                f"Qtd total: {dados['quantidade']} | "
                f"Total: R$ {dados['total']:.2f}"
            )
            print(texto)
            linhas_relatorio.append(texto)

        rodape = "=" * 40
        linha_total = f"TOTAL GERAL DE TODOS OS SERVICOS: R$ {total_geral:.2f}"
        print(rodape)
        print(linha_total)

        linhas_relatorio.append(rodape)
        linhas_relatorio.append(linha_total)

        with open(ARQUIVO_SAIDA, mode="w", encoding="utf-8") as saida:
            saida.write("\n".join(linhas_relatorio) + "\n")

        print(f"\nRelatorio guardado em: {ARQUIVO_SAIDA}")
