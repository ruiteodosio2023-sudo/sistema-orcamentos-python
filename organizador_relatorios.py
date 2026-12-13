import json
import os
import shutil

ARQUIVO_PRECOS = "precos.json"
PASTA_RELATORIOS = "relatorios_gerados"

PRECOS_PADRAO = {
    "limpeza": 150.0,
    "traducao": 45.0,
    "planilha": 80.0
}

def carregar_precos():
    if not os.path.exists(ARQUIVO_PRECOS):
        with open(ARQUIVO_PRECOS, mode="w", encoding="utf-8") as f:
            json.dump(PRECOS_PADRAO, f, indent=2, ensure_ascii=False)
        return dict(PRECOS_PADRAO)

    with open(ARQUIVO_PRECOS, mode="r", encoding="utf-8") as f:
        return json.load(f)

def guardar_precos(precos):
    with open(ARQUIVO_PRECOS, mode="w", encoding="utf-8") as f:
        json.dump(precos, f, indent=2, ensure_ascii=False)

def mostrar_precos(precos):
    print("\n--- TABELA DE PRECOS (JSON) ---")
    for servico, valor in precos.items():
        print(f"{servico}: R$ {float(valor):.2f}")

def atualizar_preco(precos):
    servico = input("Nome do servico: ").strip().lower()
    if not servico:
        print("Servico invalido.")
        return
    try:
        novo_valor = float(input("Novo valor unitario (ex.: 95.0): "))
        if novo_valor < 0:
            print("O valor nao pode ser negativo.")
            return
    except ValueError:
        print("Digite um numero valido.")
        return

    precos[servico] = novo_valor
    guardar_precos(precos)
    print(f"Preco atualizado: {servico} -> R$ {novo_valor:.2f}")

def mover_relatorios_txt():
    os.makedirs(PASTA_RELATORIOS, exist_ok=True)
    movidos = 0

    for nome in os.listdir("."):
        if nome.endswith(".txt") and os.path.isfile(nome):
            destino = os.path.join(PASTA_RELATORIOS, nome)
            shutil.move(nome, destino)
            movidos += 1

    print(f"Relatorios movidos para '{PASTA_RELATORIOS}/': {movidos}")

precos = carregar_precos()

while True:
    print("\n=== JSON & ORGANIZACAO DE ARQUIVOS ===")
    print("1 - Ver tabela de precos")
    print("2 - Adicionar / atualizar preco no JSON")
    print("3 - Mover ficheiros .txt para relatorios_gerados/")
    print("4 - Sair")

    escolha = input("Escolha uma opcao: ").strip()

    if escolha == "1":
        mostrar_precos(precos)
    elif escolha == "2":
        atualizar_precos(precos)
    elif escolha == "3":
        mover_relatorios_txt()
    elif escolha == "4":
        print("A encerrar...")
        break
    else:
        print("Opcao invalida. Digite de 1 a 4.")
