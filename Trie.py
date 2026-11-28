class NoTrie:
    def __init__(self):
        self.filhos = {}                 # letra -> NoTrie (o "ponteiro" é a referência guardada aqui)
        self.eh_fim_de_palavra = False   # True se uma palavra termina neste nó


class Trie:
    def __init__(self):
        self.raiz = NoTrie()             # nó vazio: representa o prefixo vazio

    def inserir(self, palavra):
        atual = self.raiz                # o cursor é local e sempre começa na raiz
        for char in palavra:
            if char not in atual.filhos:
                atual.filhos[char] = NoTrie()   # cria o nó e guarda a referência numa só ação
            atual = atual.filhos[char]          # avança, o nó já existisse ou tenha sido criado agora
        atual.eh_fim_de_palavra = True   # fora do laço: vale também para palavras que já eram prefixo de outras

    def buscar(self, prefixo):
        # Fase 1: descer até o nó do último char do prefixo
        atual = self.raiz
        for char in prefixo:
            if char not in atual.filhos:
                return []                # prefixo inexistente: nenhuma sugestão
            atual = atual.filhos[char]

        # Fase 2: coletar, em pré-ordem, todas as palavras abaixo desse nó
        sugestoes = []
        self._coletar(atual, prefixo, sugestoes)
        return sugestoes

    def _coletar(self, no, palavra_atual, sugestoes):
        if no.eh_fim_de_palavra:         # o nó é visitado antes dos filhos (pré-ordem)
            sugestoes.append(palavra_atual)
        for char, filho in no.filhos.items():
            self._coletar(filho, palavra_atual + char, sugestoes)


if __name__ == "__main__":
    