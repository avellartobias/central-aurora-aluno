"""Execute da raiz com python -m app.servidor."""
import argparse
from contextlib import closing
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlsplit

from . import banco


def pagina(titulo, corpo):
    return f"""<!doctype html><html lang="pt-BR"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1"><title>{titulo} · Central Aurora</title>
    <style>body{{font:17px/1.5 system-ui,sans-serif;background:#faf8f2;color:#173d3c;margin:auto;
    padding:1.5em;max-width:56rem}}header{{border-bottom:1px solid #a6b8ac;padding-bottom:1em}}
    section{{background:white;padding:1em 1.4em;margin:1em 0;border:1px solid #d5ded7;border-radius:9px}}
    label{{display:block;margin:.6em 0}}button,input,select{{font:inherit;max-width:100%}}
    button{{background:#195451;color:white;border:0;padding:.4em .8em;border-radius:4px}}
    a{{color:#155854}}li{{margin:.7em 0}}h1,h2{{line-height:1.2}}</style>
    <header><a href="/">Central Aurora</a> · Operações</header><main><h1>{titulo}</h1>{corpo}</main></html>"""


def inicio(db):
    opcoes = "".join(f'<option value="{escape(r["codigo"])}">{escape(r["nome"])}</option>'
                     for r in db.execute("SELECT * FROM categorias ORDER BY nome"))
    itens = "".join(f'<li><a href="/pedido?{urlencode({"id":p["protocolo"]})}">{escape(p["protocolo"])}'
                    f' · {escape(p["titulo"])}</a><br>{escape(p["responsavel"])} · {escape(p["impacto"])}'
                    f' · {escape(p["prazo"] or "sem prazo")}</li>' for p in banco.fila(db))
    return pagina("Fila de atendimento", f"""<section><h2>Pedidos abertos</h2><ol>{itens}</ol></section>
    <section><h2>Abrir pedido</h2><form action="/abrir" method="post">
    <label>Título <input name="titulo" required></label><label>Categoria <select name="categoria">{opcoes}</select></label>
    <label>Impacto <select name="impacto"><option>individual</option><option>equipe</option></select></label>
    <label>Prazo desejado <input type="date" name="prazo"></label><button>Registrar pedido</button></form></section>
    <section><h2>Consultar protocolo</h2><form action="/pedido"><label>Protocolo <input name="id" required></label>
    <button>Consultar</button></form></section>""")


def detalhe(p):
    formulario = ""
    if p["status"] == "aberto":
        formulario = f"""<form action="/concluir" method="post"><input type="hidden" name="id" value="{escape(p['protocolo'])}">
        <label>Como foi resolvido? <input name="resolucao"></label><button>Concluir pedido</button></form>"""
    return pagina(escape(p["protocolo"]), f"""<section><h2>{escape(p['titulo'])}</h2>
    <p>{escape(p['nome'])} · {escape(p['responsavel'])} · {escape(p['impacto'])}</p>
    <p>Prazo: {escape(p['prazo'] or 'sem prazo')} · Status: {escape(p['status'])}</p>
    <p>Resolução: {escape(p['resolucao'] or 'sem registro')}</p>{formulario}</section>""")


class Central(BaseHTTPRequestHandler):
    def responder(self, codigo, html):
        corpo = html.encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        rota = urlsplit(self.path)
        with closing(banco.conectar(self.server.arquivo)) as db:
            if rota.path == "/":
                return self.responder(200, inicio(db))
            if rota.path == "/pedido":
                protocolo = parse_qs(rota.query).get("id", [""])[0].strip().upper()
                pedido = banco.consultar(db, protocolo)
                if pedido:
                    return self.responder(200, detalhe(pedido))
        self.responder(404, pagina("Não encontrado", '<a href="/">Voltar à fila</a>'))

    def do_POST(self):
        tamanho = int(self.headers.get("Content-Length", "0"))
        if tamanho < 0 or tamanho > 65536:
            return self.responder(413, pagina("Formulário muito grande", "Reduza o texto."))
        campos = parse_qs(self.rfile.read(tamanho).decode(), keep_blank_values=True)
        def campo(nome):
            return campos.get(nome, [""])[0]
        try:
            with closing(banco.conectar(self.server.arquivo)) as db:
                if self.path == "/abrir":
                    protocolo = banco.abrir(db, campo("titulo"), campo("categoria"), campo("impacto"), campo("prazo"))
                elif self.path == "/concluir":
                    protocolo = campo("id")
                    banco.concluir(db, protocolo, campo("resolucao"))
                else:
                    return self.responder(404, pagina("Não encontrado", "Volte à fila."))
        except ValueError as erro:
            return self.responder(400, pagina("Revise o pedido", f'<p>{escape(str(erro))}</p><a href="/">Voltar à fila</a>'))
        self.send_response(303)
        self.send_header("Location", "/pedido?" + urlencode({"id": protocolo}))
        self.end_headers()


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--porta", type=int, default=8765)
    cli.add_argument("--banco", type=Path, default=banco.RAIZ / "local/aurora.sqlite3")
    args = cli.parse_args()
    args.banco.parent.mkdir(parents=True, exist_ok=True)
    with closing(banco.conectar(args.banco)) as db:
        banco.preparar(db)
    with HTTPServer(("127.0.0.1", args.porta), Central) as servidor:
        servidor.arquivo = args.banco
        print(f"Central Aurora em http://127.0.0.1:{servidor.server_port} · Ctrl+C encerra.", flush=True)
        servidor.serve_forever()


if __name__ == "__main__":
    main()
