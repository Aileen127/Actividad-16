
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
        libros.append(libro1)
        print("El libro ha sido agregado correctamente.")

    except ValueError:
        print("Ha ingresado un dato inválido, intente de nuevo.")

    except Exception as e:
        print(f"Error detectado, intente de nuevo {e}")

def eliminar():
    buscar_libro = input("Ingresa el titulo del libro que deseas eliminar: ").lower()
    encontrado = False
    for libro in libros:
        if libro.titulo == buscar_libro:
            libros.remove(libro)
            print("El estudiante ha sido removido correctamente.")
            encontrado = True
            break
        if not encontrado:
            print("El libro no se encuentra dentro de la biblioteca.")





