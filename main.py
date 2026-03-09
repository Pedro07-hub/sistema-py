import sqlite3

conexao = sqlite3.connect("pedidos.db")
cursor = conexao.cursor()

def cadastrar_cliente():
    nome = input("Digite o nome do cliente: ")
    empresa = input("Digite a empresa: ")
    telefone = input("Digite o telefone: ")

    cursor.execute(
        "INSERT INTO clientes (nome, empresa, telefone) VALUES (?, ?, ?)",
        (nome, empresa, telefone)
    )

    conexao.commit()
    print("Cliente cadastrado com sucesso!")

def listar_clientes():
    cursor.execute("SELECT * FROM clientes")

    clientes = cursor.fetchall()

    for cliente in clientes:
        print(cliente)

while True:

    print("\n1 - Cadastrar cliente")
    print("2 - Listar clientes")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_cliente()

    elif opcao == "2":
        listar_clientes()

    elif opcao == "3":
        break