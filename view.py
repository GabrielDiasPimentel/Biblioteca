import sqlite3


def connect():
    conn = sqlite3.connect('biblioteca.db')
    return conn

def insert_book(titulo, autor, editora, ano, isbn):
    conn = connect()
    conn.execute("INSERT INTO livros (titulo, autor, editora, ano, isbn) VALUES (?, ?, ?, ?, ?)", (titulo, autor, editora, ano, isbn))
    conn.commit()
    conn.close()

def get_books():
    conn = sqlite3.connect('biblioteca.db')
    c = conn.cursor()
    c.execute("SELECT * FROM livros")
    books = c.fetchall()
    conn.close()
    return books

def insert_user(nome, sobrenome, endereco, email, telefone):
    conn = connect()
    conn.execute("INSERT INTO usuarios (nome, sobrenome, endereco, email, telefone) VALUES (?, ?, ?, ?, ?)", (nome, sobrenome, endereco, email, telefone))
    conn.commit()
    conn.close()

def get_users():
    conn = sqlite3.connect('biblioteca.db')
    c = conn.cursor()
    c.execute("SELECT * FROM usuarios")
    users = c.fetchall()
    conn.close()
    return users

def insert_loan(id_livro, id_usuario, data_emprestimo, data_devolucao):
    conn = connect()
    conn.execute("INSERT INTO emprestimos (id_livro, id_usuario, data_emprestimo, data_devolucao) VALUES (?, ?, ?, ?)", (id_livro, id_usuario, data_emprestimo, data_devolucao))
    conn.commit()
    conn.close()

def get_books_on_loan():
    conn = connect()
    result = conn.execute("SELECT emprestimos.id, livros.titulo, usuarios.nome, usuarios.sobrenome, emprestimos.data_emprestimo, emprestimos.data_devolucao \
                        FROM livros \
                        INNER JOIN emprestimos ON livros.id = emprestimos.id_livro \
                        INNER JOIN usuarios ON usuarios.id = emprestimos.id_usuario \
                        WHERE emprestimos.data_devolucao IS NULL").fetchall()
    conn.close()
    return result

def update_loan_return_date(id_emprestimo, data_devolucao):
    conn = connect()
    conn.execute("UPDATE emprestimos SET data_devolucao = ? WHERE id = ?", (data_devolucao, id_emprestimo))
    conn.commit()
    conn.close()
