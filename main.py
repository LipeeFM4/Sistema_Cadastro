import json

def salvar_usuarios(usuarios):
    with open("usuarios.json", "w") as arquivo:
        json.dump(usuarios, arquivo, indent=4)

def carregar_usuarios():
    try:
        with open("usuarios.json", "r") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []
    
def pedir_idade():
    while True:
        idade_input = input("Idade: ")

        if idade_input.isdigit():
            return int(idade_input)
        else:
            print("Digite apenas números!")


def cadastrar_usuario(usuarios):
    print("-" * 30)

    nome = input("Nome: ")
    idade = pedir_idade()

    usuario = {
        "nome": nome,
        "idade": idade
    }

    usuarios.append(usuario)
    salvar_usuarios(usuarios)

    print("Usuário cadastrado com sucesso!")


def listar_usuarios(usuarios):
    if not usuarios:
        print("Nenhum usuário cadastrado!")
        return

    for i, u in enumerate(usuarios):
        print(f"{i} - Nome: {u['nome']}, Idade: {u['idade']}")


def remover_usuario(usuarios):

    listar_usuarios(usuarios)

    while True:
        remover_input = input("Digite o número do usuário que deseja remover: ")

        if remover_input.isdigit():
            remover = int(remover_input)

            if 0 <= remover < len(usuarios):
                usuarios.pop(remover)
                salvar_usuarios(usuarios)
                print("Usuário removido com sucesso!")
                break
            else:
                print("Número inválido!")
        else:
            print("Digite apenas números!")


def editar_usuario(usuarios):

    listar_usuarios(usuarios)

    while True:
        alterar_input = input("Digite o número do usuário que deseja alterar: ")

        if alterar_input.isdigit():
            alterar = int(alterar_input)

            if 0 <= alterar < len(usuarios):
                usuarios[alterar]["nome"] = input("Novo nome: ")
                usuarios[alterar]["idade"] = pedir_idade()
                salvar_usuarios(usuarios)
                print("Alteração concluída!")
                break
            else:
                print("Número inválido!")
        else:
            print("Digite apenas números!")


# PROGRAMA PRINCIPAL
usuarios = carregar_usuarios()

while True:
    print("\n1 - Cadastrar")
    print("2 - Listar")
    print("3 - Remover")
    print("4 - Editar")
    print("5 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar_usuario(usuarios)

    elif opcao == "2":
        listar_usuarios(usuarios)

    elif opcao == "3":
        remover_usuario(usuarios)

    elif opcao == "4":
        editar_usuario(usuarios)

    elif opcao == "5":
        confirm = input("Tem certeza que deseja sair? (s/n): ").lower()
        if confirm == "s":
            print("Programa encerrado!")
            break

    else:
        print("Opção inválida!")