python
import sqlite3
from contextlib import closing


DB_PATH = "banco_de_dados.db"


def fazer_login(usuario, senha, caminho_db=DB_PATH):
    """Valida as credenciais sem concatenar dados de entrada na consulta SQL."""
    query = """
        SELECT 1
        FROM usuarios
        WHERE username = ? AND password = ?
        LIMIT 1
    """

    with closing(sqlite3.connect(caminho_db)) as conexao:
        resultado = conexao.execute(query, (usuario, senha)).fetchone()

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."