from app.calculos import calcular_total_com_desconto


def test_pedido_vazio(pedido_vazio):
    assert calcular_total_com_desconto(pedido_vazio) == 0


def test_pedido_simples_sem_desconto(pedido_simples):
    total = calcular_total_com_desconto(pedido_simples)
    assert total == 57.0


def test_pedido_premium_com_desconto(pedido_premium):
    total = calcular_total_com_desconto(pedido_premium)
    assert total == 99.0 
    
    
def test_arquivo_log(arquivo_log_temporario):
    arquivo_log_temporario.write("Teste de log\n")

   
    assert not arquivo_log_temporario.closed
    
import pytest
from app.calculos import dividir_conta


def test_deve_falhar_ao_dividir_por_zero(pedido_simples):
    with pytest.raises(ZeroDivisionError):
        dividir_conta(pedido_simples, 0)