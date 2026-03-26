def calcular_total_com_desconto(pedido: dict) -> float:
    total = sum(item.get("preco", 0) for item in pedido.get("itens", []))

    if total > 100:
        total *= 0.9  
    return total

def dividir_conta(pedido: dict, numero_pessoas: int) -> float:
    total = sum(item.get("preco", 0) for item in pedido.get("itens", []))

    return total / numero_pessoas