from Trie import Trie
from persistencia import carregar, adicionar

def main():
    trie = Trie()
    carregar(trie)

    while True:
        print()
        print("O que você deseja fazer?")
        print("1 - Digitar um prefixo")
        print("2 - Cadastrar uma nova palavra")
        print("3 - Sair")
        opcao = input("Opção: ").strip()

        if opcao == "1":
            prefixo = input("Digite o prefixo: ")
            sugestoes = trie.buscar(prefixo)
            if not prefixo.strip():
                print("Digite ao menos uma letra.")
            elif sugestoes:
                for sugestao in sugestoes:
                    print(sugestao)
            else:
                print("Nenhuma sugestão encontrada.")
                resposta = input("Deseja cadastrar? (s/n): ").strip().lower()
                if resposta in ("s", "sim"):
                    if adicionar(trie, prefixo):
                        print("Palavra cadastrada.")
                    else:
                        print("Palavra já cadastrada ou inválida.")
        elif opcao == "2":
            palavra = input("Digite a nova palavra: ")
            if adicionar(trie, palavra):
                print("Palavra cadastrada.")
            else:
                print("Palavra já cadastrada ou inválida.")
        elif opcao == "3":
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()