import io
import unittest
from contextlib import redirect_stdout

from kit.__main__ import main
from kit.escolher import escolher
from kit.preparo import ITENS, conferir


class TestEscolher(unittest.TestCase):
    def test_padrao_e_nuvem_com_dois_provedores(self):
        r = escolher()
        self.assertIn("nuvem", r["nome"])
        self.assertIn("DOIS provedores", r["sai_do_pc"])

    def test_privado_e_ollama_custo_zero(self):
        r = escolher(privado=True)
        self.assertIn("Ollama", r["nome"])
        self.assertIn("US$ 0", r["custo"])

    def test_privado_pouca_memoria_avisa(self):
        self.assertIn("8 GB", escolher(privado=True, ram_gb=8)["porque"])

    def test_mac_intel_espera(self):
        self.assertIn("Esperar", escolher(sistema="mac-intel")["nome"])

    def test_windows_e_linux_preview(self):
        for s in ("windows", "linux"):
            self.assertIn("preview", escolher(sistema=s)["porque"])

    def test_pro_usa_skydive(self):
        self.assertIn("Skydive", escolher(chatgpt_pro=True)["nome"])

    def test_pro_na_europa_nao_usa_skydive(self):
        self.assertNotIn("Skydive", escolher(chatgpt_pro=True, europa=True)["nome"])

    def test_plus_usa_plano_pelo_codex(self):
        self.assertIn("Codex", escolher(chatgpt=True)["nome"])

    def test_sempre_comeca_em_dry_run(self):
        for kw in ({}, {"privado": True}, {"chatgpt": True}, {"sistema": "linux"}):
            self.assertTrue(escolher(**kw)["modo_inicial"].startswith("dry-run"))

    def test_entradas_invalidas(self):
        with self.assertRaises(ValueError):
            escolher(sistema="amiga")
        with self.assertRaises(ValueError):
            escolher(ram_gb=0)


class TestPreparo(unittest.TestCase):
    def test_tudo_feito(self):
        r = conferir("s" * len(ITENS))
        self.assertTrue(r["pronto"])
        self.assertEqual(r["feitos"], len(ITENS))

    def test_falta_conta_de_teste(self):
        r = conferir("ssssnsssssss")
        self.assertFalse(r["pronto"])
        self.assertEqual(r["faltam"][0]["item"], 5)
        self.assertIn("conta de teste", r["faltam"][0]["o_que"])

    def test_aceita_espacos_e_virgulas(self):
        self.assertTrue(conferir("s,s,s,s,s s s s s s s s")["pronto"])

    def test_numero_errado_de_respostas(self):
        with self.assertRaises(ValueError):
            conferir("sss")


class TestLinhaDeComando(unittest.TestCase):
    def rodar(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            cod = main(list(args))
        return cod, buf.getvalue()

    def test_escolher(self):
        cod, out = self.rodar("escolher", "--privado")
        self.assertEqual(cod, 0)
        self.assertIn("Use: FreeFall + IA no seu Mac", out)

    def test_preparo_lista(self):
        cod, out = self.rodar("preparo")
        self.assertEqual(cod, 0)
        self.assertIn("12. ", out)

    def test_preparo_incompleto_sai_1(self):
        cod, out = self.rodar("preparo", "nsssssssssss")
        self.assertEqual(cod, 1)
        self.assertIn("AINDA NÃO", out)

    def test_raiox_pasta_inexistente_sai_2(self):
        cod, _ = self.rodar("raiox", "/nao/existe")
        self.assertEqual(cod, 2)


if __name__ == "__main__":
    unittest.main()
