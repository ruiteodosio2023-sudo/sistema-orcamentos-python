from __future__ import annotations

import csv
import json
from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ARQUIVO_PRECOS = BASE_DIR / "precos.json"
ARQUIVO_CSV = BASE_DIR / "orcamentos.csv"
CABECALHO_CSV = ["cliente", "servico", "quantidade", "valor_unitario", "total"]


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
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as erro:
        raise RuntimeError(f"Erro ao ler {caminho.name}: {erro}") from erro

    if not isinstance(dados, dict):
        raise ValueError(f"{caminho.name} deve conter um objeto JSON.")

    precos: dict[str, float] = {}
    for servico, valor in dados.items():
        chave = str(servico).strip().lower()
        preco = float(valor)
        if chave and preco > 0:
            precos[chave] = preco
    return precos


def ja_existe(orcamento: Orcamento, caminho_csv: Path = ARQUIVO_CSV) -> bool:
    if not caminho_csv.exists():
        return False

    alvo = [item.strip().lower() for item in orcamento.to_csv_row()]
    with caminho_csv.open(mode="r", newline="", encoding="utf-8-sig") as f:
        leitor = csv.reader(f, delimiter=";")
        next(leitor, None)
        for linha in leitor:
            normalizada = [col.strip().lower() for col in linha]
            if normalizada == alvo:
                return True
    return False


def registar_orcamento(orcamento: Orcamento, caminho_csv: Path = ARQUIVO_CSV) -> bool:
    if ja_existe(orcamento, caminho_csv):
        return False

    arquivo_existe = caminho_csv.exists()
    with caminho_csv.open(mode="a", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f, delimiter=";")
        if not arquivo_existe:
            escritor.writerow(CABECALHO_CSV)
        escritor.writerow(orcamento.to_csv_row())
    return True


def main() -> int:
    try:
        precos = carregar_precos()
    except (RuntimeError, ValueError) as erro:
        print(f"Erro: {erro}")
        return 1

    if not precos:
        print("Ficheiro precos.json nao encontrado ou vazio. Rode o organizador_relatorios.py primeiro.")
        return 1

    print("Servicos disponiveis:", ", ".join(precos.keys()))
    cliente = " ".join(input("Nome do cliente: ").strip().split()).title()
    if not cliente:
        print("Nome do cliente invalido.")
        return 1

    servico = input("Servico: ").strip().lower()
    if servico not in precos:
        print("Servico nao consta no precos.json.")
        return 1

    try:
        quantidade = float(input("Quantidade: ").replace(",", "."))
    except ValueError:
        print("Quantidade invalida. Digite um numero.")
        return 1

    if quantidade <= 0:
        print("Quantidade deve ser maior que zero.")
        return 1

    orcamento = Orcamento(
        cliente=cliente,
        servico=servico,
        quantidade=quantidade,
        valor_unitario=precos[servico],
    )

    if not registar_orcamento(orcamento):
        print("Aviso: orcamento duplicado ignorado.")
        return 0

    print(
        f"Registado: {orcamento.cliente} | {orcamento.servico} | "
        f"{orcamento.quantidade} x R$ {orcamento.valor_unitario:.2f} = R$ {orcamento.total:.2f}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())