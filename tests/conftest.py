import pytest


@pytest.fixture
def pedido_vazio():
    return {
        "endereco_entrega": "Rua A",
        "itens": []
    }


@pytest.fixture
def pedido_simples():
    return {
        "endereco_entrega": "Rua B",
        "itens": [
            {"nome": "Produto 1", "preco": 30.0},
            {"nome": "Produto 2", "preco": 27.0}
        ]
    }


@pytest.fixture
def pedido_premium():
    return {
        "endereco_entrega": "Rua C",
        "itens": [
            {"nome": "Produto 1", "preco": 60.0},
            {"nome": "Produto 2", "preco": 50.0}
        ]
    }
@pytest.fixture
def arquivo_log_temporario():
    arquivo = open("log_teste.txt", "w")

    yield arquivo  

    arquivo.close()  