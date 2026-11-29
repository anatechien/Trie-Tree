import os

from Trie import normalizar

CAMINHO_PADRAO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dicionario.txt")


def carregar(trie, caminho=CAMINHO_PADRAO): #lê o dicionario.txt e insere cada linha na Trie. 
    if not os.path.exists(caminho):
        return
    with open(caminho, encoding="utf-8") as arquivo:  #para interpretação dos acentos no Windows
        for linha in arquivo:
            trie.inserir(linha)


def adicionar(trie, palavra, caminho=CAMINHO_PADRAO): #insere a palavra na Trie e, se ela for nova, add no dicionario.txt.
    palavra = normalizar(palavra)
    adicionou = trie.inserir(palavra)
    if adicionou:
        with open(caminho, "a", encoding="utf-8") as arquivo:  #para interpretação dos acentos no Windows
            arquivo.write(palavra + "\n")
    return adicionou