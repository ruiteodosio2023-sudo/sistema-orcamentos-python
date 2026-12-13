import csv
import os

PRECOS = {
    "limpeza": 150.0,
    "traducao": 45.0,
    "planilha": 80.0
}

ARQUIVO_CSV = "orcamentos.csv"
ARQUIVO_TXT = "relatorio_final.txt"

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

def registar_orcamento():
    cliente = input("Nome do cliente: ").strip().title()
    servico = input("Servico (limpeza, traducao, planilha): ").strip().lower()

    if not cliente or not servico:
        print("Cliente e servico sao obrigatorios.")
        return

    try:
        quantidade = float(input("Quantidade: "))
    except ValueError:
        print("Quantidade invalida. Use apenas numeros.")
        return

    valor_unitario, total = calcular_total(servico, quantidade)
    linha = [cliente, servico, quantidade, f"{valor_unitario:.2f}", f"{total:.2f}"]

    if ja_existe(linha):
        print("Aviso: orcamento duplicado ignorado.")
        return

    arquivo_existe = os.path.exists(ARQUIVO_CSV)
    with open(ARQUIVO_CSV, mode="a", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f, delimiter=";")
        if not arquivo_existe:
            escritor.writerow(["cliente", "servico", "quantidade", "valor_unitario", "total"])
        escritor.writerow(linha)

    print(f"Registado: {cliente} | {servico} | Total: R$ {total:.2f}")

def ler_registos(filtro_cliente="", filtro_servico=""):
    if not os.path.exists(ARQUIVO_CSV):
        return []
    resultados = []
    with open(ARQUIVO_CSV, mode="r", encoding="utf-8") as f:
        leitor = csv.DictReader(f, delimiter=";")
        for linha in leitor:
            c = linha["cliente"].strip()
            s = linha["servico"].strip().lower()
            if filtro_cliente and filtro_cliente not in c.lower():
                continue
            if filtro_servico and filtro_servico != s:
                continue
            resultados.append(linha)
    return resultados

def consultar_csv():
    fc = input("Filtrar por cliente (ou Enter para todos): ").strip().lower()
    fs = input("Filtrar por servico (ou Enter para todos): ").strip().lower()
    registos = ler_registos(fc, fs)

    if not registos:
        print("Nenhum registo encontrado.")
        return

    soma = 0.0
    print("\n--- REGISTOS ENCONTRADOS ---")
    for r in registos:
        val = float(r["total"])
        soma += val
        print(f"{r['cliente']} | {r['servico']} | Qtd: {r['quantidade']} | R$ {val:.2f}")
    print(f"Total: {len(registos)} registo(s) | Soma: R$ {soma:.2f}")

def resumo_por_servico():
    registos = ler_registos()
    if not registos:
        print("Sem dados no CSV.")
        return

    totais = {}
    contagem = {}
    for r in registos:
        s = r["servico"].strip().lower()
        val = float(r["total"])
        totais[s] = totais.get(s, 0.0) + val
        contagem[s] = contagem.get(s, 0) + 1

    print("\n--- RESUMO POR SERVICO ---")
    for s, total in totais.items():
        print(f"{s}: {contagem[s]} registo(s) | R$ {total:.2f}")

def exportar_txt():
    registos = ler_registos()
    if not registos:
        print("Sem dados para exportar.")
        return

    soma = 0.0
    with open(ARQUIVO_TXT, mode="w", encoding="utf-8") as out:
        out.write("=== RELATORIO GERAL DE ORCAMENTOS ===\n")
        for r in registos:
            val = float(r["total"])
            soma += val
            out.write(f"{r['cliente']} | {r['servico']} | Qtd: {r['quantidade']} | R$ {val:.2f}\n")
        out.write(f"\nTotal de registos: {len(registos)}\n")
        out.write(f"Faturacao total: R$ {soma:.2f}\n")

    print(f"Relatorio exportado para {ARQUIVO_TXT} (R$ {soma:.2f}).")

while True:
    print("\n=== SISTEMA DE ORCAMENTOS ===")
    print("1 - Registar novo orcamento")
    print("2 - Consultar / filtrar orcamentos")
    print("3 - Resumo por servico")
    print("4 - Exportar relatorio para TXT")
    print("5 - Sair")

    opcao = input("Escolha uma opcao: ").strip()

    if opcao == "1":
        registar_orcamento()
    elif opcao == "2":
        consultar_csv()
    elif opcao == "3":
        resumo_por_servico()
    elif opcao == "4":
        exportar_txt()
    elif opcao == "5":
        print("A encerrar...")
        break
    else:
        print("Opcao invalida. Digite um numero de 1 a 5.")
