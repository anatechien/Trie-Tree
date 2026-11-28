import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "app"))

import unittest

from Trie import Trie


class TestTrie(unittest.TestCase):
    def setUp(self):
        self.trie = Trie()

    def test_inserir_palavra_nova_retorna_true(self):
        self.assertTrue(self.trie.inserir("casa"))

    def test_inserir_palavra_repetida_retorna_false(self):
        self.trie.inserir("casa")
        self.assertFalse(self.trie.inserir("casa"))

    def test_inserir_vazio_ou_so_espacos_retorna_false_e_nao_marca_a_raiz(self):
        self.assertFalse(self.trie.inserir(""))
        self.assertFalse(self.trie.inserir("   "))
        self.assertFalse(self.trie.raiz.eh_fim_de_palavra)

    def test_buscar_encontra_palavra_inserida(self):
        self.trie.inserir("casa")
        self.assertEqual(self.trie.buscar("casa"), ["casa"])

    def test_buscar_prefixo_devolve_todas_as_palavras_derivadas(self):
        for palavra in ["casa", "caso", "cama", "lua"]:
            self.trie.inserir(palavra)
        self.assertCountEqual(self.trie.buscar("ca"), ["casa", "caso", "cama"])
        self.assertCountEqual(self.trie.buscar("cas"), ["casa", "caso"])

    def test_palavra_que_e_prefixo_de_outra_aparece_junto_com_ela(self):
        self.trie.inserir("car")
        self.trie.inserir("carro")
        self.assertCountEqual(self.trie.buscar("car"), ["car", "carro"])
        self.assertEqual(self.trie.buscar("carr"), ["carro"])

    def test_prefixo_inexistente_devolve_lista_vazia(self):
        self.trie.inserir("casa")
        self.assertEqual(self.trie.buscar("x"), [])
        self.assertEqual(self.trie.buscar("casas"), [])

    def test_prefixo_vazio_ou_so_espacos_devolve_lista_vazia(self):
        self.trie.inserir("casa")
        self.assertEqual(self.trie.buscar(""), [])
        self.assertEqual(self.trie.buscar("   "), [])

    def test_maiusculas_e_espacos_nas_pontas_sao_normalizados(self):
        self.trie.inserir("  CASA ")
        self.assertEqual(self.trie.buscar("Ca "), ["casa"])

    def test_acentos_contam_como_letras_diferentes(self):
        for palavra in ["avo", "avô", "avó"]:
            self.trie.inserir(palavra)
        self.assertCountEqual(self.trie.buscar("av"), ["avo", "avô", "avó"])
        self.assertEqual(self.trie.buscar("avô"), ["avô"])

    def test_acento_decomposto_equivale_ao_acento_composto(self):
        self.trie.inserir("cafe\u0301")
        self.assertEqual(self.trie.buscar("café"), ["café"])

    def test_palavra_de_uma_letra(self):
        self.trie.inserir("a")
        self.assertEqual(self.trie.buscar("a"), ["a"])

    def test_prefixos_compartilhados_reaproveitam_os_nos(self):
        self.trie.inserir("casa")
        self.trie.inserir("caso")
        self.assertEqual(len(self.trie.raiz.filhos), 1)
        no_cas = self.trie.raiz.filhos["c"].filhos["a"].filhos["s"]
        self.assertEqual(set(no_cas.filhos), {"a", "o"})

    def test_flag_de_fim_de_palavra_so_onde_a_palavra_termina(self):
        self.trie.inserir("car")
        self.trie.inserir("carro")
        no_ca = self.trie.raiz.filhos["c"].filhos["a"]
        no_car = no_ca.filhos["r"]
        self.assertFalse(no_ca.eh_fim_de_palavra)
        self.assertTrue(no_car.eh_fim_de_palavra)
        self.assertFalse(no_car.filhos["r"].eh_fim_de_palavra)
        self.assertTrue(no_car.filhos["r"].filhos["o"].eh_fim_de_palavra)


if __name__ == "__main__":
    unittest.main()