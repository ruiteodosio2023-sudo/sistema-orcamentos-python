from __future__ import annotations

import json
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ARQUIVO_PRECOS = BASE_DIR / "precos.json"
PASTA_RELATORIOS = BASE_DIR / "relatorios_gerados"


def carregar_precos(caminho: Path = ARQUIVO_PRECOS) -> dict[str, float]:
    if not caminho.exists():
        return {}
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as erro:
        raise RuntimeError(f"Erro ao ler {caminho.name}: {erro}") from erro

    if not isinstance(dados, dict):
        raise ValueError(f"{caminho.name} deve conter um objeto JSON.")

    precos: dict[str, float] = {}
    for servico, valor in dados.items():
        chave = str(servico).strip().lower()
        if not chave:
            continue
        try:
            preco = float(str(valor).strip().replace(",", "."))
        except (TypeError, ValueError):
            continue
        if preco >= 0:
            precos[chave] = preco
    return precos


def guardar_precos(precos: dict[str, float], caminho: Path = ARQUIVO_PRECOS) -> None:
    conteudo = json.dumps(precos, indent=2, ensure_ascii=False) + "\n"
    caminho.write_text(conteudo, encoding="utf-8")


def mostrar_precos(precos: dict[str, float]) -> None:
    if not precos:
        print("Nenhum preco registado.")
        return
    print("\n--- TABELA DE PRECOS ---")
    for servico, valor in sorted(precos.items()):
        print(f"  {servico}: R$ {valor:.2f}")


def atualizar_precos(precos: dict[str, float]) -> None:
    servico = input("Nome do servico: ").strip().lower()
    if not servico:
        print("Servico invalido.")
        return

    try:
        raw = input("Novo valor unitario (ex.: 95.0): ").strip().replace(",", ".")
        novo_valor = float(raw)
    except ValueError:
        print("Digite um numero valido.")
        return

    if novo_valor < 0:
        print("O valor nao pode ser negativo.")
        return

    precos[servico] = novo_valor
    guardar_precos(precos)
    print(f"Preco atualizado: {servico} -> R$ {novo_valor:.2f}")


def mover_relatorios_txt(
    pasta_origem: Path = BASE_DIR,
    pasta_destino: Path = PASTA_RELATORIOS,
) -> int:
    pasta_destino.mkdir(parents=True, exist_ok=True)
    movidos = 0

    for ficheiro in sorted(pasta_origem.glob("*.txt")):
        if not ficheiro.is_file():
            continue
        destino = pasta_destino / ficheiro.name
        if destino.exists():
            destino.unlink()
        shutil.move(str(ficheiro), str(destino))
        movidos += 1

    print(f"Relatorios movidos para '{pasta_destino.name}/': {movidos}")
    return movidos


def main() -> int:
    try:
        precos = carregar_precos()
    except (RuntimeError, ValueError) as erro:
        print(f"Erro: {erro}")
        return 1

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
            return 0
        else:
            print("Opcao invalida. Digite de 1 a 4.")


if __name__ == "__main__":
    raise SystemExit(main())