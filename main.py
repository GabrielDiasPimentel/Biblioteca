from view import *

def show_menu():
    print("Selecione uma opção:")
    print("1. Cadastrar novo livro")
    print("2. Cadastrar novo usuário")
    print("3. Exibir todos os usuarios cadastrados")
    print("4. Emprestar um livro")
    print("5. Alterar data de devolução do livro")
    print("6. Exibir todos os livros emprestados")
    print("7. Exibir todos os livros cadastrados")
    print("0. Sair")

    choice = input("Digite o número da opção desejada: ")
    return choice

while True:
    choice = show_menu()

    if choice == "1":
        title = input("Título do livro: ")
        author = input("Nome do autor: ")
        publisher = input("Nome da editora: ")
        year = input("Ano de publicação: ")
        isbn = input("ISBN: ")

        insert_book(title, author, publisher, year, isbn)
        print("Livro cadastrado.")

    elif choice == "2":
        first_name = input("Primeiro nome do usuário: ")
        last_name = input("Sobrenome do usuário: ")
        address = input("Endereço do usuário: ")
        email = input("E-mail do usuário: ")
        phone = input("Telefone do usuário: ")

        insert_user(first_name, last_name, address, email, phone)
        print("Usuário cadastrado.")

    elif choice == '3':
        print("Listando todos os usuários...\n")
        users = get_users()
        for user in users:
            print(f"ID: {user[0]}\nNome: {user[1]}\nTelefone: {user[5]}\nEmail: {user[4]}\n")


    elif choice == "4":
        user_id = input("ID do usuário: ")
        book_id = input("ID do livro: ")

        insert_loan(user_id, book_id, None, None)
        print("Empréstimo realizado.")

    elif choice == "5":
        loan_id = input("ID do empréstimo: ")
        return_date = input("Nova data de devolução (formato: AAAA-MM-DD): ")

        update_loan_return_date(loan_id, return_date)
        print("Data de devolução atualizada.")

    elif choice == "6":
        books_on_loan = get_books_on_loan()
        print("Livros emprestados:")
        for book in books_on_loan:
            print(f"ID empréstimo: {book[0]},Título: {book[1]}, Nome do usuário: {book[2]} {book[3]}, Data do empréstimo: {book[4]}, Data da devolução: {book[5]}")

    elif choice == "7":
        books = get_books()
        print("Livros:")
        for book in books:
            print(f"Título: {book[1]}, Autor: {book[2]}, Editora: {book[3]}, Ano: {book[4]}, ISBN: {book[5]}")

    elif choice == "0":
        break

    else:
        print("Favor selecionar uma opção válida, opção escolhida inválida.")