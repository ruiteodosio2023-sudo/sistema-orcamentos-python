precos = {
    "limpeza": 150.0,
    "traducao": 45.0,
    "planilha": 80.0
}

historico = []
soma_geral = 0.0

while True:
    cliente = input("Nome do cliente: ").strip().title()
    servico = input("Servico (limpeza, traducao, planilha): ").strip().lower()
    quantidade = float(input("Quantidade: "))

    valor_unitario = precos.get(servico, 0.0)
    total = quantidade * valor_unitario
    soma_geral = soma_geral + total

    resumo = f"{cliente} | {servico} | {quantidade} x R$ {valor_unitario:.2f} = R$ {total:.2f}"
    historico.append(resumo)

    continuar = input("Deseja adicionar outro orcamento? (s/n): ").strip().lower()
    if continuar != "s":
        break

print("\n--- RESUMO DOS ORCAMENTOS ---")
for item in historico:
    print(item)

print(f"\nQuantidade de registros: {len(historico)}")
print(f"Soma geral: R$ {soma_geral:.2f}")
