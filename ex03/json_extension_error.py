class JsonExtensionError(Exception):
    def __init__(self, arquivo: str):
        mensagem = f"File '{arquivo}' is not a valid json."
        super().__init__(mensagem)
