import pytest
from typing import Any
from pydantic import ValidationError
from account import Account
from validate import valida_arquivo_json, criar_conta


@pytest.mark.parametrize(
    "arquivo, expected",
    [("user.json", True), ("user.txt", False), ("user.doc", False)],
    ids=["json", "txt", "doc"],
)
def test_valida_arquivo_json(arquivo: str, expected: bool) -> None:
    assert valida_arquivo_json(arquivo) == expected


@pytest.mark.parametrize(
    "dados, campo_erro",
    [
        ({"name": 123,"age": 43,"email": "claramelo1982@42sp.org.br","balance": 1000.00}, "name"),
        ({"age": "xxx","email": "claramelo1982@42sp.org.br","balance": 1000.00}, "name"),
        ({"name": "Clara Melo","age": "xxx","email": "claramelo1982@42sp.org.br","balance": 1000.00}, "age"),
        ({"name": "Clara Melo","email": "claramelo1982@42sp.org.br","balance": 1000.00}, "age"),
        ({"name": "Clara Melo","age": 43,"email": 0,"balance": 1000.00}, "email"),
        ({"name": "Clara Melo","age": 43,"balance": 1000.00}, "email"),
        ({"name": "Clara Melo","age": 43,"email": "claramelo1982@42sp.org.br","balance": "abcd"}, "balance"),
        ({"name": "Clara Melo","age": 43,"email": "claramelo1982@42sp.org.br"}, "balance")
    ]
)
def test_validacao_conta_levanta_erro(dados:Any, campo_erro:str) -> None:
    with pytest.raises(ValidationError) as exc_info:
        criar_conta(dados)
    
    assert campo_erro in str(exc_info.value)


def teste_criar_conta() -> None:
    dados = {"name": "Clara Melo","age": 43,"email": "claramelo1982@42sp.org.br","balance": 1000.00}
    resultado = criar_conta(dados)
    assert resultado.name == "Clara Melo"
    assert resultado.age == 43
    assert resultado.email == "claramelo1982@42sp.org.br"
    assert resultado.balance == 1000.0