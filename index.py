import sqlite3

# Conectar ao banco de dados (cria se não existir)
conn = sqlite3.connect('livros.db')
cursor = conn.cursor()

# Criar tabela livros
cursor.execute("""
CREATE TABLE IF NOT EXISTS livros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT,
    autor TEXT,
    ano INTEGER
)
""")

# Inserir livros (exemplo com 3)
livros = [
    ("Dom Casmurro", "Machado de Assis", 1899),
    ("O Alquimista", "Paulo Coelho", 1988),
    ("1984", "George Orwell", 1949)
]

cursor.executemany("INSERT INTO livros (titulo, autor, ano) VALUES (?, ?, ?)", livros)
conn.commit()

# Listar todos os livros
print("Todos os livros:")
for row in cursor.execute("SELECT * FROM livros"):
    print(row)

# Atualizar o ano de um livro
cursor.execute("UPDATE livros SET ano = 2000 WHERE id = 1")
conn.commit()

# Remover um livro pelo ID
cursor.execute("DELETE FROM livros WHERE id = 2")
conn.commit()

# Consultas adicionais conforme o exercício...

# Fechar a conexão
conn.close()
