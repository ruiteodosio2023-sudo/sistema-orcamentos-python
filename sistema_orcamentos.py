from __future__ import annotations

import csv
import json
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ARQUIVO_CSV = BASE_DIR / "orcamentos.csv"
ARQUIVO_PRECOS = BASE_DIR / "precos.json"
ARQUIVO_TXT = BASE_DIR / "relatorio_geral_orcamentos.txt"
CABECALHO_CSV = ["cliente", "servico", "quantidade", "valor_unitario", "total"]
DELIMITADOR_CSV = ";"


@dataclass(frozen=True)
class RegistoOrcamento:
    cliente: str
    servico: str
    quantidade: float
    valor_unitario: float
    total: float

    def to_csv_row(self) -> list[str]:
        return [
            self.cliente,
            self.servico,
            f"{self.quantidade:.2f}",
            f"{self.valor_unitario:.2f}",
            f"{self.total:.2f}",
        ]


def _parse_float(valor: str | None) -> float:
    if valor is None:
        raise ValueError("Valor vazio")
    return float(valor.strip().replace(",", "."))


def carregar_precos(caminho: Path = ARQUIVO_PRECOS) -> dict[str, float]:
    if not caminho.exists():
        return {}
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError):
        return {}

    if not isinstance(dados, dict):
        return {}

    precos: dict[str, float] = {}
    for servico, valor in dados.items():
        chave = str(servico).strip().lower()
        if not chave:
            continue
        try:
            preco = _parse_float(str(valor))
        except ValueError:
            continue
        if preco > 0:
            precos[chave] = preco
    return precos


def ler_registos(caminho_csv: Path = ARQUIVO_CSV) -> list[RegistoOrcamento]:
    if not caminho_csv.exists():
        return []

    registos: list[RegistoOrcamento] = []
    with caminho_csv.open(mode="r", newline="", encoding="utf-8-sig") as ficheiro:
        leitor = csv.DictReader(ficheiro, delimiter=DELIMITADOR_CSV)
        for linha in leitor:
            cliente = (linha.get("cliente") or "").strip()
            servico = (linha.get("servico") or "").strip().lower()
            if not cliente or not servico:
                continue
            try:
                qtd = _parse_float(linha.get("quantidade"))
                unit = _parse_float(linha.get("valor_unitario"))
                total = _parse_float(linha.get("total"))
            except ValueError:
                continue
            registos.append(
                RegistoOrcamento(
                    cliente=cliente,
                    servico=servico,
                    quantidade=qtd,
                    valor_unitario=unit,
                    total=total,
                )
            )
    return registos


def registar_orcamento(
    precos: dict[str, float],
    caminho_csv: Path = ARQUIVO_CSV,
) -> None:
    if not precos:
        print("Tabela de precos indisponivel (verifique precos.json).")
        return

    cliente = " ".join(input("Nome do cliente: ").strip().split()).title()
    if not cliente:
        print("Nome do cliente invalido.")
        return

    servicos_txt = ", ".join(sorted(precos.keys()))
    servico = input(f"Servico ({servicos_txt}): ").strip().lower()
    if servico not in precos:
        print("Servico nao consta no precos.json.")
        return

    try:
        quantidade = _parse_float(input("Quantidade: "))
    except ValueError:
        print("Quantidade invalida.")
        return

    if quantidade <= 0:
        print("Quantidade deve ser maior que zero.")
        return

    valor_unitario = precos[servico]
    total = quantidade * valor_unitario
    registo = RegistoOrcamento(
        cliente=cliente,
        servico=servico,
        quantidade=quantidade,
        valor_unitario=valor_unitario,
        total=total,
    )

    arquivo_existe = caminho_csv.exists()
    with caminho_csv.open(mode="a", newline="", encoding="utf-8") as ficheiro:
        escritor = csv.writer(ficheiro, delimiter=DELIMITADOR_CSV)
        if not arquivo_existe:
            escritor.writerow(CABECALHO_CSV)
        escritor.writerow(registo.to_csv_row())

    print(
        f"Registado: {registo.cliente} | {registo.servico} | "
        f"{registo.quantidade} x R$ {registo.valor_unitario:.2f} = R$ {registo.total:.2f}"
    )


def consultar_csv(caminho_csv: Path = ARQUIVO_CSV) -> None:
    registos = ler_registos(caminho_csv)
    if not registos:
        print("Sem registos disponiveis.")
        return

    termo = input("Filtrar por cliente (ou Enter para todos): ").strip().lower()
    filtrados = (
        [r for r in registos if termo in r.cliente.lower()] if termo else registos
    )

    if not filtrados:
        print(f"Nenhum registo encontrado para '{termo}'.")
        return

    print("\n--- ORCAMENTOS ---")
    for r in filtrados:
        print(
            f"{r.cliente} | {r.servico} | Qtd: {r.quantidade} | "
            f"Unit.: R$ {r.valor_unitario:.2f} | Total: R$ {r.total:.2f}"
        )


def resumo_por_servico(caminho_csv: Path = ARQUIVO_CSV) -> None:
    registos = ler_registos(caminho_csv)
    if not registos:
        print("Sem registos para resumir.")
        return

    totais: defaultdict[str, float] = defaultdict(float)
    contagem: defaultdict[str, int] = defaultdict(int)

    for r in registos:
        totais[r.servico] += r.total
        contagem[r.servico] += 1

    print("\n--- RESUMO POR SERVICO ---")
    for servico, total in sorted(totais.items(), key=lambda item: item[1], reverse=True):
        print(f"{servico}: {contagem[servico]} registo(s) | R$ {total:.2f}")


def exportar_txt(
    caminho_csv: Path = ARQUIVO_CSV,
    caminho_txt: Path = ARQUIVO_TXT,
) -> None:
    registos = ler_registos(caminho_csv)
    if not registos:
        print("Sem dados para exportar.")
        return

    soma = sum(r.total for r in registos)
    linhas = ["=== RELATORIO GERAL DE ORCAMENTOS ==="]
    for r in registos:
        linhas.append(
            f"{r.cliente} | {r.servico} | Qtd: {r.quantidade} | R$ {r.total:.2f}"
        )
    linhas.append(f"\nTotal de registos: {len(registos)}")
    linhas.append(f"Faturacao total: R$ {soma:.2f}")

    caminho_txt.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"Relatorio exportado para {caminho_txt} (R$ {soma:.2f}).")


def main() -> int:
    precos = carregar_precos()

    while True:
        print("\n=== SISTEMA DE ORCAMENTOS ===")
        print("1 - Registar novo orcamento")
        print("2 - Consultar / filtrar orcamentos")
        print("3 - Resumo por servico")
        print("4 - Exportar relatorio para TXT")
        print("5 - Sair")

        opcao = input("Escolha uma opcao: ").strip()
        if opcao == "1":
            registar_orcamento(precos)
        elif opcao == "2":
            consultar_csv()
        elif opcao == "3":
            resumo_por_servico()
        elif opcao == "4":
            exportar_txt()
        elif opcao == "5":
            print("A encerrar...")
            return 0
        else:
            print("Opcao invalida. Digite um numero de 1 a 5.")


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\nOperacao interrompida pelo utilizador.")
        raise SystemExit(130)