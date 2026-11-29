# Autocompletar com Trie Clássica
Programa interativo de terminal, em Python, que sugere palavras a partir de um prefixo digitado, como o autocompletar de um teclado de celular. O dicionário é mantido em memória em uma Trie N-ária (árvore de prefixos) e persistido em um arquivo de texto, o `dicionario.txt`.

## Como executar

No terminal, entre na pasta do projeto e rode:

```bash
python main.py
```

O programa carrega o `dicionario.txt` e abre o menu.

## Menu

1.(Digitar um prefixo) Lista as palavras que começam com o texto digitado. Se nada for digitado, o programa pede ao menos uma letra. Se não existir nenhuma palavra com esse começo, pergunta `Deseja cadastrar?`. A resposta `s` ou `sim` grava esse texto na Trie e no `dicionario.txt`. Quando já existem sugestões, como em `car`, o prefixo não vira palavra nova.
2.(Cadastrar uma nova palavra) Inclui a palavra na Trie e acrescenta uma linha no `dicionario.txt`. Palavra repetida, vazia ou só com espaços não é gravada.
3.(Sair)Encerra o programa.

---
## Funcionamento 
A Trie guarda palavras letra por letra. Palavras com o mesmo começo compartilham o mesmo caminho até o ponto em que se diferenciam. Cada nó representa um prefixo e guarda os caminhos possíveis para a próxima letra.

`filhos`: dicionário em que a chave é uma letra e o valor é o próximo nó. Os ponteiros só existem para as letras que realmente aparecem.
`eh_fim_de_palavra`: indica que uma palavra termina naquele nó. É necessária porque uma palavra pode ser o começo de outra.

A persistência dos dados é feita a partir de um arquivo `dicionario.txt` que é usado para montar a árvore toda vez que o programa é reiniciado.

### Regras
- Acentos contam. ex: avo, avô e avó são palavras diferentes.

---
## Operações


1. `Trie.py`
    1.1. `inserir` que:
    - Chama a função `normalizar`.
    - Percorre letra e letra e as insere dentro da Trie.
    - Quando a palavra termina ela insere o atributo `eh_fim_de_palavra = True`.
    - O(m) sendo m o tamanho da palavra.

    1.2. `normalizar` que:
    - Remove espaços e quebras de linha das pontas;
    - Converte a composição dos acentos para a forma NFC (o mesmo caractere pode ser representado como um único caractere ou como uma letra seguida de um acento combinante).
    - Converte para minúsculas.

    1.3. `buscar` que:
    - Percorre a árvore de cima para baixo até o fim do prefixo e coleta todas as subárvores como sugestões de autocomplete.
    - Cada nó com `eh_fim_de_palavra = True` gera uma sugestão.
    - Ordem das sugestões: pré-ordem. (na ordem de criação)
    - O(m).

2. `persistencia.py`
    2.1. `carregar` que:
    - Lê o `dicionario.txt` e insere cada linha dentro da Trie.

    2.2. `adicionar` que:
    - Se o usuário quiser inserir uma palavra nova na Trie é acrescentado uma nova palavra ao `dicionario.txt`.
    - Palavras repetidas ou vazias não entram na Trie.


