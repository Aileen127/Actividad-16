
class Libro:
    def __init__(self, titulo, autor, year):
        self.titulo = titulo
        self.autor = autor
        self.year = year

    def mostrar_lista(self):
        print(f"Titulo: {self.titulo} - Autor: {self.autor} - Año de publicación: {self.year}")


libros = []

# Funcion agregar

def agregar_libro():
    try:
        titulo = input("Ingresa el titulo del libro: ").lower()
        autor = input("Ingresa el autor del libro: ").lower()
        year = int(input("Ingresa el año de pulicación del libro: "))
        libro1 = Libro(titulo, autor, year)



