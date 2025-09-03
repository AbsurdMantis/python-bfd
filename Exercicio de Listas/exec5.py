from exec1 import livros

try:
    livros.remove("Silêncio dos Inocentes")
    print("'Silêncio dos Inocentes' foi removido")
except ValueError:
    print("Livro não encontrado no array livros. \n")