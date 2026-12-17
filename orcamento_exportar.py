import csv
import os

PRECOS = {
    "limpeza": 150.0,
    "traducao": 45.0,
    "planilha": 80.0
}

ARQUIVO_CSV = "orcamentos.csv"

def calcular_total(servico, quantidade):
    valor_unitario = PRECOS.get(servico, 0.0)
    return valor_unitario, quantidade * valor_unitario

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

def salvar_csv(linha_dados):
    if ja_existe(linha_dados):
        print("Aviso: orcamento duplicado ignorado para nao repetir no CSV.")
        return False

    arquivo_existe = os.path.exists(ARQUIVO_CSV)
    with open(ARQUIVO_CSV, mode="a", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f, delimiter=";")
        if not arquivo_existe:
            escritor.writerow(["cliente", "servico", "quantidade", "valor_unitario", "total"])
        escritor.writerow(linha_dados)
    return True

historico = []
soma_geral = 0.0

while True:
    cliente = input("Nome do cliente: ").strip().title()
    servico = input("Servico (limpeza, traducao, planilha): ").strip().lower()

    try:
        quantidade = float(input("Quantidade: "))
    except ValueError:
        print("Quantidade invalida. Digite um numero (ex.: 2 ou 2.5).")
        continue

    valor_unitario, total = calcular_total(servico, quantidade)
    linha = [cliente, servico, quantidade, f"{valor_unitario:.2f}", f"{total:.2f}"]

    if salvar_csv(linha):
        soma_geral += total
        resumo = f"{cliente} | {servico} | {quantidade} x R$ {valor_unitario:.2f} = R$ {total:.2f}"
        historico.append(resumo)

    if input("Deseja adicionar outro orcamento? (s/n): ").strip().lower() != "s":
        break

print("\n--- RESUMO FINAL ---")
for item in historico:
    print(item)

print(f"\nTotal de registros novos: {len(historico)}")
print(f"Soma geral dos novos: R$ {soma_geral:.2f}")
print(f"Dados guardados em: {ARQUIVO_CSV}")
