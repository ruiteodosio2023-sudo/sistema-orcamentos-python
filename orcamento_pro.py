PRECOS = {
    "limpeza": 150.0,
    "traducao": 45.0,
    "planilha": 80.0
}

def calcular_total(servico, quantidade):
    valor_unitario = PRECOS.get(servico, 0.0)
    return valor_unitario, quantidade * valor_unitario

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
    soma_geral += total

    resumo = f"{cliente} | {servico} | {quantidade} x R$ {valor_unitario:.2f} = R$ {total:.2f}"
    historico.append(resumo)

    if input("Deseja adicionar outro orcamento? (s/n): ").strip().lower() != "s":
        break

print("\n--- RESUMO FINAL ---")
for item in historico:
    print(item)

print(f"\nTotal de registros: {len(historico)}")
print(f"Soma geral: R$ {soma_geral:.2f}")
