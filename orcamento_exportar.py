from __future__ import annotations

import csv
import json
from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ARQUIVO_PRECOS = BASE_DIR / "precos.json"
ARQUIVO_CSV = BASE_DIR / "orcamentos.csv"
CABECALHO_CSV = ["cliente", "servico", "quantidade", "valor_unitario", "total"]
DELIMITADOR_CSV = ";"


@dataclass(frozen=True)
class Orcamento:
    cliente: str
    servico: str
    quantidade: float
    valor_unitario: float

    @property
    def total(self) -> float:
        return self.quantidade * self.valor_unitario

    def to_csv_row(self) -> list[str]:
        return [
            self.cliente,
            self.servico,
            f"{self.quantidade:.2f}",
            f"{self.valor_unitario:.2f}",
            f"{self.total:.2f}",
        ]


def carregar_precos(caminho: Path = ARQUIVO_PRECOS) -> dict[str, float]:
    if not caminho.exists():
        return {}
    dados = json.loads(caminho.read_text(encoding="utf-8-sig"))
    if not isinstance(dados, dict):
        return {}

    precos: dict[str, float] = {}
    for servico, valor in dados.items():
        chave = str(servico).strip().lower()
        try:
            preco = float(str(valor).strip().replace(",", "."))
        except (TypeError, ValueError):
            continue
        if chave and preco > 0:
            precos[chave] = preco
    return precos


def ja_existe(orcamento: Orcamento, caminho_csv: Path = ARQUIVO_CSV) -> bool:
    if not caminho_csv.exists():
        return False

    alvo = [item.strip().lower() for item in orcamento.to_csv_row()]
    with caminho_csv.open(mode="r", newline="", encoding="utf-8-sig") as f:
        leitor = csv.reader(f, delimiter=DELIMITADOR_CSV)
        next(leitor, None)
        for linha in leitor:
            normalizada = [col.strip().lower() for col in linha]
            if normalizada == alvo:
                return True
    return False


def salvar_csv(orcamento: Orcamento, caminho_csv: Path = ARQUIVO_CSV) -> bool:
    if ja_existe(orcamento, caminho_csv):
        print("Aviso: orcamento duplicado ignorado para nao repetir no CSV.")
        return False

    arquivo_existe = caminho_csv.exists()
    with caminho_csv.open(mode="a", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f, delimiter=DELIMITADOR_CSV)
        if not arquivo_existe:
            escritor.writerow(CABECALHO_CSV)
        escritor.writerow(orcamento.to_csv_row())
    return True


def main() -> int:
    precos = carregar_precos()
    if not precos:
        print("Ficheiro precos.json nao encontrado ou vazio.")
        return 1

    historico: list[str] = []
    soma_geral = 0.0
    servicos_txt = ", ".join(sorted(precos.keys()))

    while True:
        cliente = " ".join(input("Nome do cliente: ").strip().split()).title()
        if not cliente:
            print("Nome do cliente invalido.")
            continue

        servico = input(f"Servico ({servicos_txt}): ").strip().lower()
        if servico not in precos:
            print("Servico nao consta no precos.json.")
            continue

        try:
            quantidade = float(input("Quantidade: ").strip().replace(",", "."))
        except ValueError:
            print("Quantidade invalida. Digite um numero (ex.: 2 ou 2.5).")
            continue

        if quantidade <= 0:
            print("Quantidade deve ser maior que zero.")
            continue

        orcamento = Orcamento(
            cliente=cliente,
            servico=servico,
            quantidade=quantidade,
            valor_unitario=precos[servico],
        )

        if salvar_csv(orcamento):
            soma_geral += orcamento.total
            historico.append(
                f"{orcamento.cliente} | {orcamento.servico} | "
                f"{orcamento.quantidade} x R$ {orcamento.valor_unitario:.2f} = R$ {orcamento.total:.2f}"
            )

        if input("Deseja adicionar outro orcamento? (s/n): ").strip().lower() != "s":
            break

    print("\n--- RESUMO FINAL ---")
    for item in historico:
        print(item)

    print(f"\nTotal de registros novos: {len(historico)}")
    print(f"Soma geral dos novos: R$ {soma_geral:.2f}")
    print(f"Dados guardados em: {ARQUIVO_CSV}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())