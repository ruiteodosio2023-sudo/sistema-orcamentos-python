precos = {
    "limpeza": 150.0,
    "traducao": 45.0,
    "planilha": 80.0
}

historico = []

cliente = input("Nome do cliente: ").strip().title()
servico = input("Servico (limpeza, traducao, planilha): ").strip().lower()
quantidade = float(input("Quantidade: "))

valor_unitario = precos.get(servico, 0.0)
total = quantidade * valor_unitario

resumo = f"{cliente} | {servico} | {quantidade} x R$ {valor_unitario:.2f} = R$ {total:.2f}"
historico.append(resumo)

print(f"\nTotal do orcamento: R$ {total:.2f}")
print(f"Total de orcamentos no historico: {len(historico)}")
print("Ultimo registro:", historico[-1])
