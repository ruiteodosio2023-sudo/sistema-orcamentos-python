from __future__ import annotations

import csv
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ARQUIVO_CSV = BASE_DIR / "orcamentos.csv"
ARQUIVO_SAIDA = BASE_DIR / "relatorio_servicos.txt"
DELIMITADOR_CSV = ";"


@dataclass
class ResumoServico:
    registos: int = 0
    quantidade: float = 0.0
    total: float = 0.0

    def adicionar(self, qtd: float, valor_total: float) -> None:
        self.registos += 1
        self.quantidade += qtd
        self.total += valor_total


def _parse_float(valor: str | None) -> float:
    if valor is None:
        raise ValueError("Campo vazio")
    texto = valor.strip().replace(",", ".")
    return float(texto)


def agregar_por_servico(caminho_csv: Path = ARQUIVO_CSV) -> dict[str, ResumoServico]:
    resumo: defaultdict[str, ResumoServico] = defaultdict(ResumoServico)

    with caminho_csv.open(mode="r", newline="", encoding="utf-8-sig") as ficheiro:
        leitor = csv.DictReader(ficheiro, delimiter=DELIMITADOR_CSV)
        for linha in leitor:
            servico = (linha.get("servico") or "").strip().lower()
            if not servico:
                continue
            try:
                qtd = _parse_float(linha.get("quantidade"))
                valor_total = _parse_float(linha.get("total"))
            except ValueError:
                continue

            resumo[servico].adicionar(qtd, valor_total)

    return dict(resumo)


def formatar_relatorio(resumo: dict[str, ResumoServico]) -> list[str]:
    linhas = [
        "RESUMO POR TIPO DE SERVICO",
        "=" * 40,
    ]
    total_geral = 0.0

    ordenado = sorted(resumo.items(), key=lambda item: item[1].total, reverse=True)
    for servico, dados in ordenado:
        total_geral += dados.total
        linhas.append(
            f"Servico: {servico} | "
            f"Registos: {dados.registos} | "
            f"Qtd total: {dados.quantidade} | "
            f"Total: R$ {dados.total:.2f}"
        )

    rodape = "=" * 40
    linhas.append(rodape)
    linhas.append(f"TOTAL GERAL DE TODOS OS SERVICOS: R$ {total_geral:.2f}")
    return linhas


def guardar_relatorio(linhas: list[str], caminho_saida: Path = ARQUIVO_SAIDA) -> None:
    caminho_saida.write_text("\n".join(linhas) + "\n", encoding="utf-8")


def main() -> int:
    if not ARQUIVO_CSV.exists():
        print("Ficheiro orcamentos.csv nao encontrado. Crie pelo menos um orcamento primeiro.")
        return 1

    resumo = agregar_por_servico(ARQUIVO_CSV)
    if not resumo:
        print("Nenhum dado valido encontrado em orcamentos.csv.")
        return 1

    linhas = formatar_relatorio(resumo)
    print("\n--- RESUMO POR TIPO DE SERVICO ---")
    for linha in linhas[2:-2]:
        print(linha)
    print(linhas[-2])
    print(linhas[-1])

    guardar_relatorio(linhas, ARQUIVO_SAIDA)
    print(f"\nRelatorio guardado em: {ARQUIVO_SAIDA}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())