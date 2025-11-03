import sys
from pathlib import Path
import json
from typing import Any
from account import Account
from json_extension_error import JsonExtensionError
from pydantic import ValidationError


def valida_arquivo_json(arquivo: str) -> bool:
    """Valida se a string de entrada é um arquivo com extensão .json"""
    caminho = Path(arquivo)
    return caminho.suffix == ".json"


def criar_conta(dados: Any) -> Account:
    """Cria classe Account a partir de um json"""
    return Account.model_validate(dados)


if __name__ == "__main__":
    if not valida_arquivo_json(sys.argv[1]):
        raise JsonExtensionError(sys.argv[1])

    try:
        with open(sys.argv[1], "r", encoding="utf-8") as arquivo_json:
            dados = json.load(arquivo_json)
            criar_conta(dados)
    except FileNotFoundError:
        print("File not found.")
    except ValidationError as e:
        print("Validation Error:")
        for err in e.errors():
            field = err["loc"][0]
            msg = err["msg"]
            print(f" - {field}: {msg}")
