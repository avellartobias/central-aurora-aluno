import unittest
from contextlib import closing
from uuid import uuid4

from app import banco


class Base(unittest.TestCase):
    def setUp(self):
        local = banco.RAIZ / "local"
        local.mkdir(exist_ok=True)
        self.arquivo = local / f"teste-{uuid4().hex}.sqlite3"
        self.addCleanup(self.arquivo.unlink, missing_ok=True)
        self.db = banco.conectar(self.arquivo)
        self.addCleanup(self.db.close)
        banco.preparar(self.db)

    def test_carga_idempotente_e_catalogo(self):
        banco.preparar(self.db)
        self.assertEqual(self.db.execute("SELECT count(*) FROM pedidos").fetchone()[0], 12)
        self.assertEqual(len(banco.fila(self.db)), 8)
        self.assertEqual(banco.consultar(self.db, "A011")["responsavel"], "Almoxarifado")

    def test_abre_sem_prazo_e_persiste(self):
        primeiro = banco.abrir(self.db, "Tela azul", "TEC", "equipe")
        segundo = banco.abrir(self.db, "Outra tela", "TEC", "individual")
        self.assertNotEqual(primeiro, segundo)
        banco.concluir(self.db, primeiro, "Cabo trocado")
        with closing(banco.conectar(self.arquivo)) as outra:
            banco.preparar(outra)
            pedido = banco.consultar(outra, primeiro)
            self.assertEqual((pedido["status"], pedido["resolucao"]), ("concluido", "Cabo trocado"))
            self.assertNotIn(primeiro, [p["protocolo"] for p in banco.fila(outra)])

    def test_entrada_invalida(self):
        for campos in [(" ", "TEC", "equipe", ""), ("X", "XYZ", "equipe", ""),
                       ("X", "TEC", "todos", ""), ("X", "TEC", "individual", "2026-02-30")]:
            with self.subTest(campos=campos), self.assertRaises(ValueError):
                banco.abrir(self.db, *campos)

    def test_preserva_historico(self):
        self.assertEqual(banco.consultar(self.db, "A009")["resolucao"], "")
        with self.assertRaises(ValueError):
            banco.concluir(self.db, "A008", "Segunda resposta")
        self.assertEqual(banco.consultar(self.db, "A008")["resolucao"], "Kit entregue no balcão.")
