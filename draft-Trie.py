
class NoTrie:
    def __init__(self):
        self.filhos = {}
        self.eh_fim_de_palavra = False #atributo pra identificar uma palavra termina neste nó


class Trie:
    def __init__(self):
        self.raiz = NoTrie()

    def inserir(self, palavra):

        #começa na raiz (variável local atual)
        #loop até as letras da palavra acabarem 
            #se repete para cada letra da palavra

            #busca o prox char no dicionário de ponteiros
                #se encontrar o char 
                    #avança para o prox nó (atual = prox nó)      
                #se não
                    #criar um nó novo e guardá-lo no dicionário
                    #avança para o nó novo (atual = nó novo)

        #quando as letras acabam
            #marca atual.eh_fim_de_palavra como True


    #algoritmo p percorrer as árvores que sobraram: pre-ordem
    def buscar(self, pedaco_palavra):

        #loop: descer até o nó do último char do pedaço de palavra
            #começa na raiz

            #verifica se tem o char nos ponteiros do nó atual
                #se tem avança para o nó do char
                #se não contém então o pedaço da palavra não existe e devolve lista vazia


        # recurssão: a partir do nó onde a descida parou
            
            #cada chamada da função recebe o nó e a palavra formada até ali
            #percorre todas as árvores em pre-ordem
                #cada nó com a flag (self.eh_fim_de_palavra verdadeira,
                #com a palavra formada pelo prefixo 
                #mais as letras do caminho é um elemento dentro da lista de sugestões.



    #método pra percorrer a subárvore em pré-ordem e coleta as palavras
    def _coletar(self, no, palavra_atual, sugestoes):
        #recebe o nó atual, a palavra formada até ele (prefixo + letras do caminho)
        #e a lista de sugestões, que é a mesma em todas as chamadas

        #pré-ordem: primeiro o nó atual, depois os filhos (ordem de inserção)
            #se o nó tem a flag self.eh_fim_de_palavra true
                #adiciona palavra_atual na lista de sugestões

        #para cada letra e filho no dicionário de ponteiros do nó
            #chama _coletar recursivamente com o filho, 
            #palavra_atual + a letra e a mesma lista de sugestões

        #Se o nó não tem filhos o laço não executa