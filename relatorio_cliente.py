from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ARQUIVO_CSV = BASE_DIR / "orcamentos.csv"
DELIMITADOR_CSV = ";"


@dataclass(frozen=True)
class RegistroCliente:
    cliente: str
    servico: str
    quantidade: float
    valor_unitario: float
    total: float


def _parse_float(valor: str | None) -> float:
    if valor is None:
        raise ValueError("Campo vazio")
    texto = valor.strip().replace(",", ".")
    return float(texto)


def sanitizar_nome_arquivo(busca: str) -> str:
    limpo = "".join(c if c.isalnum() or c in ("_", "-") else "_" for c in busca.strip().lower())
    return limpo or "cliente"


def buscar_por_cliente(busca: str, caminho_csv: Path = ARQUIVO_CSV) -> list[RegistroCliente]:
    termo = " ".join(busca.strip().lower().split())
    if not termo:
        return []

    encontrados: list[RegistroCliente] = []
    with caminho_csv.open(mode="r", newline="", encoding="utf-8-sig") as ficheiro:
        leitor = csv.DictReader(ficheiro, delimiter=DELIMITADOR_CSV)
        for linha in leitor:
            cliente_raw = (linha.get("cliente") or "").strip()
            if termo not in cliente_raw.lower():
                continue

            try:
                qtd = _parse_float(linha.get("quantidade"))
                unit = _parse_float(linha.get("valor_unitario"))
                total = _parse_float(linha.get("total"))
            except ValueError:
                continue

            encontrados.append(
                RegistroCliente(
                    cliente=cliente_raw,
                    servico=(linha.get("servico") or "").strip(),
                    quantidade=qtd,
                    valor_unitario=unit,
                    total=total,
                )
            )

    return encontrados


def formatar_relatorio_cliente(busca: str, registros: list[RegistroCliente]) -> str:
    total_cliente = sum(item.total for item in registros)
    linhas = [
        f"RELATORIO DO CLIENTE: {busca.strip().title()}",
        "=" * 35,
    ]
    for item in registros:
        linhas.append(
            f"Cliente: {item.cliente} | "
            f"Servico: {item.servico} | "
            f"Qtd: {item.quantidade} | "
            f"Unit.: R$ {item.valor_unitario:.2f} | "
            f"Total: R$ {item.total:.2f}"
        )
    linhas.append("=" * 35)
    linhas.append(f"TOTAL GERAL DO CLIENTE: R$ {total_cliente:.2f}")
    return "\n".join(linhas) + "\n"


def guardar_relatorio_cliente(busca: str, registros: list[RegistroCliente], base_dir: Path = BASE_DIR) -> Path:
    nome_arquivo = f"relatorio_{sanitizar_nome_arquivo(busca)}.txt"
    destino = base_dir / nome_arquivo
    conteudo = formatar_relatorio_cliente(busca, registros)
    destino.write_text(conteudo, encoding="utf-8")
    return destino


def main() -> int:
    if not ARQUIVO_CSV.exists():
        print("Ficheiro orcamentos.csv nao encontrado. Crie pelo menos um orcamento primeiro.")
        return 1

    busca = input("Nome do cliente para filtrar: ").strip().lower()
    if not busca:
        print("Nome do cliente vazio. Informe um termo para buscar.")
        return 1

    encontrados = buscar_por_cliente(busca, ARQUIVO_CSV)
    if not encontrados:
        print(f"Nenhum orcamento encontrado para '{busca}'.")
        return 0

    destino = guardar_relatorio_cliente(busca, encontrados, BASE_DIR)
    total_cliente = sum(item.total for item in encontrados)
    print(f"\nEncontrados {len(encontrados)} registo(s). Total: R$ {total_cliente:.2f}")
    print(f"Relatorio guardado em: {destino}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())