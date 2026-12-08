import csv
import json
import sqlite3
from datetime import date
from pathlib import Path

from . import regras

RAIZ = Path(__file__).resolve().parents[1]


def conectar(arquivo):
    conexao = sqlite3.connect(arquivo)
    conexao.row_factory = sqlite3.Row
    return conexao


def preparar(conexao):
    with conexao:
        conexao.execute("BEGIN IMMEDIATE")
        conexao.execute("""CREATE TABLE IF NOT EXISTS categorias (
            codigo TEXT PRIMARY KEY, nome TEXT NOT NULL, responsavel TEXT NOT NULL)""")
        conexao.execute("""CREATE TABLE IF NOT EXISTS pedidos (
            protocolo TEXT UNIQUE, titulo TEXT NOT NULL, categoria TEXT NOT NULL,
            impacto TEXT NOT NULL, prazo TEXT NOT NULL, status TEXT NOT NULL,
            resolucao TEXT NOT NULL)""")
        if conexao.execute("SELECT COUNT(*) FROM categorias").fetchone()[0]:
            return
        catalogo = json.loads((RAIZ / "dados/catalogo.json").read_text(encoding="utf-8"))
        conexao.executemany("INSERT INTO categorias VALUES (:codigo,:nome,:responsavel)",
                            catalogo["categorias"])
        with (RAIZ / "dados/pedidos.csv").open(encoding="utf-8", newline="") as entrada:
            conexao.executemany("""INSERT INTO pedidos VALUES
                (:protocolo,:titulo,:categoria,:impacto,:prazo,:status,:resolucao)""",
                                csv.DictReader(entrada))


def abrir(conexao, titulo, categoria, impacto, prazo=""):
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Informe o título.")
    if impacto not in ("equipe", "individual"):
        raise ValueError("Escolha um impacto válido.")
    if not conexao.execute("SELECT 1 FROM categorias WHERE codigo=?", (categoria,)).fetchone():
        raise ValueError("Escolha uma categoria do catálogo.")
    if prazo:
        try:
            if date.fromisoformat(prazo).isoformat() != prazo:
                raise ValueError
        except ValueError:
            raise ValueError("Informe a data no formato AAAA-MM-DD.") from None
    with conexao:
        cursor = conexao.execute("""INSERT INTO pedidos
            (titulo,categoria,impacto,prazo,status,resolucao)
            VALUES (?,?,?,?,'aberto','')""", (titulo, categoria, impacto, prazo))
        protocolo = f"N{cursor.lastrowid:06d}"
        conexao.execute("UPDATE pedidos SET protocolo=? WHERE rowid=?", (protocolo, cursor.lastrowid))
    return protocolo


CONSULTA = """SELECT p.*, c.nome, c.responsavel FROM pedidos p
              JOIN categorias c ON c.codigo=p.categoria"""


def fila(conexao):
    linhas = conexao.execute(CONSULTA + " WHERE p.status='aberto'")
    return regras.ordenar([dict(linha) for linha in linhas])


def consultar(conexao, protocolo):
    return conexao.execute(CONSULTA + " WHERE p.protocolo=?", (protocolo,)).fetchone()


def concluir(conexao, protocolo, texto):
    resposta = regras.validar_resolucao(texto)
    with conexao:
        cursor = conexao.execute("""UPDATE pedidos SET status='concluido', resolucao=?
            WHERE protocolo=? AND status='aberto'""", (resposta, protocolo))
        if not cursor.rowcount:
            raise ValueError("Pedido inexistente ou já concluído.")
