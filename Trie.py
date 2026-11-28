import unicodedata


def normalizar(palavra):
    return unicodedata.normalize("NFC", palavra.strip()).lower()


class NoTrie:
    def __init__(self):
        self.filhos = {}
        self.eh_fim_de_palavra = False


class Trie:
    def __init__(self):
        self.raiz = NoTrie()

    def inserir(self, palavra):
        palavra = normalizar(palavra)
        if not palavra:
            return False
        atual = self.raiz
        for char in palavra:
            if char not in atual.filhos:
                atual.filhos[char] = NoTrie()
            atual = atual.filhos[char]
        ja_existia = atual.eh_fim_de_palavra
        atual.eh_fim_de_palavra = True
        return not ja_existia

    def buscar(self, prefixo):
        prefixo = normalizar(prefixo)
        if not prefixo:
            return []
        atual = self.raiz
        for char in prefixo:
            if char not in atual.filhos:
                return []
            atual = atual.filhos[char]

        sugestoes = []
        self._coletar(atual, prefixo, sugestoes)
        return sugestoes

    def _coletar(self, no, palavra_atual, sugestoes):
        if no.eh_fim_de_palavra:
            sugestoes.append(palavra_atual)
        for char, filho in no.filhos.items():
            self._coletar(filho, palavra_atual + char, sugestoes)