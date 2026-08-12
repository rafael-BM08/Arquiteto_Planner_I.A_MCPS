
from pathlib import Path
from fastmcp import Client

caminho_servidor = Path(__file__).parent / "servidor.py"
cliente = Client(caminho_servidor)

def pegar_cliente():
    return cliente


