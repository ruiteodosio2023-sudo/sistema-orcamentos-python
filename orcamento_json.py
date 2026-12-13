import csv
import json
import os

ARQUIVO_PRECOS = "precos.json"
ARQUIVO_CSV = "orcamentos.csv"

def carregar_precos():
    if not os.path.exists(ARQUIVO_PRECOS):
        return {}
    with open(ARQUIVO_PRECOS, mode="r", encoding="utf-8") as f:
        return json.load(f)

def ja_existe(nova_linha):
    if not os.path.exists(ARQUIVO_CSV):
        return False
    with open(ARQUIVO_CSV, mode="r", encoding="utf-8") as f:
        leitor = csv.reader(f, delimiter=";")
        next(leitor, None)
        for linha in leitor:
            if linha == [str(x) for x in nova_linha]:
                return True
    return False

precos = carregar_precos()
if not precos:
    print("Ficheiro precos.json nao encontrado. Rode o organizador_relatorios.py primeiro.")
else:
    print("Servicos disponiveis:", ", ".join(precos.keys()))
    cliente = input("Nome do cliente: ").strip().title()
    servico = input("Servico: ").strip().lower()

    if servico not in precos:
        print("Servico nao consta no precos.json.")
    else:
        try:
            quantidade = float(input("Quantidade: "))
        except ValueError:
            print("Quantidade invalida. Digite um numero.")
        else:
            valor_unitario = float(precos[servico])
            total = quantidade * valor_unitario
            linha = [cliente, servico, quantidade, f"{valor_unitario:.2f}", f"{total:.2f}"]

            if ja_existe(linha):
                print("Aviso: orcamento duplicado ignorado.")
            else:
                arquivo_existe = os.path.exists(ARQUIVO_CSV)
                with open(ARQUIVO_CSV, mode="a", newline="", encoding="utf-8") as f:
                    escritor = csv.writer(f, delimiter=";")
                    if not arquivo_existe:
                        escritor.writerow(["cliente", "servico", "quantidade", "valor_unitario", "total"])
                    escritor.writerow(linha)
                print(f"Registado: {cliente} | {servico} | {quantidade} x R$ {valor_unitario:.2f} = R$ {total:.2f}")
