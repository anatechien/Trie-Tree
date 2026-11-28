import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "app"))

import tempfile
import unittest

from persistencia import CAMINHO_PADRAO, adicionar, carregar
from Trie import Trie


class TestPersistencia(unittest.TestCase):
    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.addCleanup(self.pasta.cleanup)
        self.caminho = os.path.join(self.pasta.name, "dicionario.txt")
        self.trie = Trie()

    def escrever(self, texto):
        with open(self.caminho, "w", encoding="utf-8") as arquivo:
            arquivo.write(texto)

    def ler_linhas(self):
        with open(self.caminho, encoding="utf-8") as arquivo:
            return arquivo.read().splitlines()

    def test_carregar_arquivo_inexistente_deixa_a_trie_vazia_e_nao_cria_o_arquivo(self):
        carregar(self.trie, self.caminho)
        self.assertEqual(self.trie.buscar("a"), [])
        self.assertFalse(os.path.exists(self.caminho))

    def test_carregar_monta_a_arvore_com_as_palavras_do_arquivo(self):
        self.escrever("casa\ncaso\ncama\nlua\n")
        carregar(self.trie, self.caminho)
        self.assertCountEqual(self.trie.buscar("ca"), ["casa", "caso", "cama"])
        self.assertEqual(self.trie.buscar("lua"), ["lua"])

    def test_carregar_ignora_linhas_vazias_e_espacos_nas_pontas(self):
        self.escrever("  casa \n\n   \ncaso\n\t\n")
        carregar(self.trie, self.caminho)
        self.assertCountEqual(self.trie.buscar("ca"), ["casa", "caso"])

    def test_carregar_converte_para_minusculo_e_mantem_acentos(self):
        self.escrever("CASA\nÁgua\n")
        carregar(self.trie, self.caminho)
        self.assertEqual(self.trie.buscar("ca"), ["casa"])
        self.assertEqual(self.trie.buscar("á"), ["água"])

    def test_carregar_aceita_palavras_repetidas_no_arquivo(self):
        self.escrever("casa\ncasa\n")
        carregar(self.trie, self.caminho)
        self.assertEqual(self.trie.buscar("ca"), ["casa"])

    def test_carregar_nao_altera_o_arquivo(self):
        self.escrever("  CASA \n\ncaso\n")
        carregar(self.trie, self.caminho)
        self.assertEqual(self.ler_linhas(), ["  CASA ", "", "caso"])

    def test_adicionar_palavra_nova_entra_na_trie_e_e_gravada_normalizada(self):
        self.escrever("casa\n")
        self.assertTrue(adicionar(self.trie, "  Caso ", self.caminho))
        self.assertEqual(self.trie.buscar("caso"), ["caso"])
        self.assertEqual(self.ler_linhas(), ["casa", "caso"])

    def test_adicionar_nao_apaga_o_que_ja_estava_no_arquivo(self):
        self.escrever("casa\ncaso\n")
        adicionar(self.trie, "cama", self.caminho)
        self.assertEqual(self.ler_linhas(), ["casa", "caso", "cama"])

    def test_adicionar_palavra_repetida_nao_duplica_a_linha(self):
        self.escrever("casa\n")
        carregar(self.trie, self.caminho)
        self.assertFalse(adicionar(self.trie, "CASA", self.caminho))
        self.assertEqual(self.ler_linhas(), ["casa"])

    def test_adicionar_vazio_ou_so_espacos_nao_grava_nada(self):
        self.assertFalse(adicionar(self.trie, "   ", self.caminho))
        self.assertFalse(adicionar(self.trie, "", self.caminho))
        self.assertFalse(os.path.exists(self.caminho))

    def test_adicionar_cria_o_arquivo_quando_ele_nao_existe(self):
        adicionar(self.trie, "casa", self.caminho)
        self.assertEqual(self.ler_linhas(), ["casa"])

    def test_adicionar_grava_acentos_em_utf8(self):
        adicionar(self.trie, "açúcar", self.caminho)
        self.assertEqual(self.ler_linhas(), ["açúcar"])

    def test_palavras_adicionadas_sobrevivem_a_uma_nova_execucao(self):
        for palavra in ["casa", "caso", "ÁGUA"]:
            adicionar(self.trie, palavra, self.caminho)
        nova_trie = Trie()
        carregar(nova_trie, self.caminho)
        self.assertCountEqual(nova_trie.buscar("ca"), self.trie.buscar("ca"))
        self.assertEqual(nova_trie.buscar("á"), ["água"])

    def test_dicionario_do_projeto_existe_e_carrega_varias_palavras(self):
        self.assertTrue(os.path.exists(CAMINHO_PADRAO))
        carregar(self.trie, CAMINHO_PADRAO)
        self.assertIn("carro", self.trie.buscar("car"))
        self.assertIn("casa", self.trie.buscar("ca"))
        self.assertGreater(len(self.trie.buscar("c")), 10)


if __name__ == "__main__":
    unittest.main()