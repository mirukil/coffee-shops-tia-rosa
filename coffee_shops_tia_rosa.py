# Exibe cabeçalho do sistema
print("================================")
print("     COFFEE SHOPS TIA ROSA")
print("================================")
print()
print("Bem-vindo ao sistema!")
print()

# Lista que armazena os produtos cadastrados.
# Cada produto possui nome e preço.
produtos = [
    {"nome": "Café Expresso", "preco": 5.00},
    {"nome": "Cappuccino", "preco": 8.00},
    {"nome": "Pão de Queijo", "preco": 6.00},
    {"nome": "Bolo de Chocolate", "preco": 7.00},
    {"nome": "Chocolate Quente", "preco": 9.50},
    {"nome": "Cookie", "preco": 3.50},
]

# Lista utilizada para armazenar os clientes cadastrados 
clientes = []

# Mantém o sistema funcionando até que o usuário escolha a opção de sair
while True:

    # Exibe o menu principal do sistema 
    print()
    print("1 - Ver produtos")
    print("2 - Cadastrar produto")
    print("3 - Fazer pedido")
    print("4 - Cadastrar cliente")
    print("5 - Ver clientes")
    print("0 - Sair")

    # Recebe a opção escolhida pelo usuário
    opcao = input("Escolha uma opção: ")

    # Opção 1: exibe todos os produtos cadastrados 
    if opcao == "1":
        print()
        print("Produtos cadastrados:")

        # Percorre a lista de produtos e exibe nome e preço
        for produto in produtos:
            print(produto["nome"], "- R$ %.2f" % produto["preco"])

    # Opção 2: permite cadastrar um novo produto
    elif opcao == "2":
        print()

        # Solicita ao usuário os dados do novo produto
        nome = input("Nome do produto: ")
        preco = float(input("Preço do produto: "))

        # Adicionar um novo produto á lista
        produtos.append({"nome": nome, "preco": preco})

        print("Produto cadastrado com sucesso!")

    # Opção 3: realiza um pedido
    elif opcao == "3":
        print()
        print("Produtos disponíveis:")

        # Exibe os produtos disponíveis para escolha
        for produto in produtos:
            print(produto["nome"], "- R$ %.2f" % produto["preco"])

        # Solicita o nome do produto que será comprado
        escolha = input("Digite o nome do produto que deseja: ")

        # Variável utilizada para verificar se o produto foi encontrado
        encontrado = False

        # Procura o produto escolhido dentro da lista 
        for produto in produtos:
            if produto["nome"] == escolha:
                encontrado = True

                #Solicita a quantidade até que o usuário informe um valor válido 
                while True:
                    try:
                        quantidade = int(input("Digite a quantidade: "))

                        # Verifica se a quantidade é maior que zero
                        if quantidade > 0:
                            break

                        print("A quantidade deve ser maior que zero.")

                    # Trata o erro caso o usuário não digite um número inteiro
                    except ValueError:
                        print("Digite um número válido!")

                # Calcula o valor total do pedido
                total = produto["preco"] * quantidade

                # Exibe o resumo do pedido
                print()
                print("===== RESUMO DO PEDIDO =====")
                print("Produto:", produto["nome"])
                print("Quantidade:", quantidade)
                print("Preço unitário: R$ %.2f" % produto["preco"])
                print("Total: R$ %.2f" % total)

        # Informa ao usuário caso o produto digitado não esteja cadastrado
        if encontrado == False:
            print("Produto não encontrado!")

    # Opção 4: cadastra um novo cliente
    elif opcao == "4":
        print()
        # Solicita o nome do cliente
        nome = input("Nome do cliente: ")

        # Adiciona o cliente á lista 
        clientes.append(nome)

        print("Cliente cadastrado com sucesso!")
    # Opção 5: exibe os clientes cadastrados
    elif opcao == "5":
        print()
        print("Clientes cadastrados:")

        # Percorre a lista e exibe cada cliente 
        for cliente in clientes:
            print(cliente)

    # Opção 0: encerra o sistema 
    elif opcao == "0":
        print()
        print("Obrigado por utilizar o Coffee Shops Tia Rosa!")
        # Encerra o loop principal
        break

    # Caso o usuário escolha uma opção que não existe
    else:
        print()
        print("Opção inválida!")