import csv
import os

ARQUIVO_CSV = "orcamentos.csv"

if not os.path.exists(ARQUIVO_CSV):
    print("Ficheiro orcamentos.csv nao encontrado. Crie pelo menos um orcamento primeiro.")
else:
    busca = input("Nome do cliente para filtrar: ").strip().lower()
    encontrados = []
    total_cliente = 0.0

    with open(ARQUIVO_CSV, mode="r", encoding="utf-8") as f:
        leitor = csv.DictReader(f, delimiter=";")
        for linha in leitor:
            cliente_atual = linha.get("cliente", "").strip().lower()
            if busca and busca in cliente_atual:
                encontrados.append(linha)
                try:
                    total_cliente += float(linha.get("total", 0))
                except ValueError:
                    pass

    if not encontrados:
        print(f"Nenhum orcamento encontrado para '{busca}'.")
    else:
        nome_limpo = "".join(c if c.isalnum() or c in ("_", "-") else "_" for c in busca)
        nome_arquivo = f"relatorio_{nome_limpo}.txt"

        with open(nome_arquivo, mode="w", encoding="utf-8") as saida:
            saida.write(f"RELATORIO DO CLIENTE: {busca.title()}\n")
            saida.write("=" * 35 + "\n")
            for item in encontrados:
                linha_txt = (
                    f"Cliente: {item.get('cliente')} | "
                    f"Servico: {item.get('servico')} | "
                    f"Qtd: {item.get('quantidade')} | "
                    f"Unit.: R$ {item.get('valor_unitario')} | "
                    f"Total: R$ {item.get('total')}\n"
                )
                saida.write(linha_txt)
            saida.write("=" * 35 + "\n")
            saida.write(f"TOTAL GERAL DO CLIENTE: R$ {total_cliente:.2f}\n")

        print(f"\nEncontrados {len(encontrados)} registo(s). Total: R$ {total_cliente:.2f}")
        print(f"Relatorio guardado em: {nome_arquivo}")
