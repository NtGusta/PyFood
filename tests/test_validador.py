import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.validador import validar_pedido


def test_pedido_valido():
    pedido = {
        "endereco_entrega": "Rua das Laranjeiras, 123",
        "itens": [
            {"nome": "Lanche", "preco": 15.00},
            {"nome": "Refrigerante", "preco": 8.00}
        ]
    }

    assert validar_pedido(pedido) is True


def test_pedido_sem_itens():
    pedido = {
        "endereco_entrega": "Rua das Laranjeiras, 123",
        "itens": []
    }

    assert validar_pedido(pedido) is False


def test_pedido_valor_minimo():
    pedido = {
        "endereco_entrega": "Rua das Laranjeiras, 123",
        "itens": [
            {"nome": "Produto", "preco": 10.00}
        ]
    }

    assert validar_pedido(pedido) is False


def test_pedido_sem_endereco():
    pedido = {
        "itens": [
            {"nome": "Lanche", "preco": 25.00}
        ]
    }

    assert validar_pedido(pedido) is False


def test_pedido_endereco_vazio():
    pedido = {
        "endereco_entrega": "",
        "itens": [
            {"nome": "Lanche", "preco": 25.00}
        ]
    }

    assert validar_pedido(pedido) is False