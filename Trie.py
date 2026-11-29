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
        palavra = normalizar(palavra) #formata para UTF-8, NFC e todas as letras minúsculas.
        if not palavra:
            return False
        atual = self.raiz #cursor local para referenciar o nó atual.
        for char in palavra:
            if char not in atual.filhos: #se a letra não estiver no dicionário de nós então a adiciona.
                atual.filhos[char] = NoTrie()
            atual = atual.filhos[char] #avança para o prox nó (atual = prox nó)
        ja_existia = atual.eh_fim_de_palavra 
        atual.eh_fim_de_palavra = True 
        return not ja_existia

    def buscar(self, prefixo):
        prefixo = normalizar(prefixo) #formata para UTF-8, NFC e todas as letras minúsculas.
        if not prefixo:
            return []
        atual = self.raiz #cursor local para referenciar o nó atual.
        for char in prefixo:
            if char not in atual.filhos:
                return [] #se a letra não está no dicionário de nós então o prefixo não existe na árvore.
            atual = atual.filhos[char]

        sugestoes = []
        self._coletar(atual, prefixo, sugestoes)
        return sugestoes

    def _coletar(self, no, palavra_atual, sugestoes):
        if no.eh_fim_de_palavra: #se o nó tem a flag self.eh_fim_de_palavra true
            sugestoes.append(palavra_atual)
        for char, filho in no.filhos.items():
            self._coletar(filho, palavra_atual + char, sugestoes)