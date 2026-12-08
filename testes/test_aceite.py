import unittest
from app import banco


class Aceite(unittest.TestCase):
    def setUp(self):
        self.db = banco.conectar(":memory:")
        self.addCleanup(self.db.close)
        banco.preparar(self.db)

    def test_rf02_ordem_do_turno(self):
        obtida = [p["protocolo"] for p in banco.fila(self.db)]
        self.assertEqual(obtida, ["A006", "A011", "A001", "A004", "A003", "A002", "A007", "A005"])

    def test_rf02_novo_pedido_participa_da_ordem(self):
        novo = banco.abrir(self.db, "Rede da unidade", "TEC", "equipe", "2026-12-08")
        self.assertEqual(banco.fila(self.db)[0]["protocolo"], novo)

    def test_rf03_recusa_resolucao_em_branco(self):
        for texto in ("", "   "):
            with self.subTest(texto=texto):
                with self.assertRaises(ValueError):
                    banco.concluir(self.db, "A001", texto)
                self.assertEqual(banco.consultar(self.db, "A001")["status"], "aberto")

    def test_rf03_registra_resolucao(self):
        banco.concluir(self.db, "A001", "  Cabo trocado.  ")
        pedido = banco.consultar(self.db, "A001")
        self.assertEqual((pedido["status"], pedido["resolucao"]), ("concluido", "Cabo trocado."))
