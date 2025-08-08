from shutil import make_archive
class Libro:
    def __init__(self, titulo, autor, year):
        self.titulo = titulo
        self.autor = autor
        self.year = year


    def mostrar_lista(self):
        print(f"Titulo: {self.titulo} - Autor: {self.autor} - Año de publicación: {self.year}", end="")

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
            print("El libro ha sido removido correctamente.")
            encontrado = True
            break
    if not encontrado:
        print("El libro no se encuentra dentro de la biblioteca.")

def mostrar():
    if not libros:
        print("La biblioteca se encuentra vacía.")
    else:
        print("\n Lista de libros")
        enumerador = 1
        for libro in libros:
            print(f"{enumerador}. ", end="")
            libro.mostrar_lista()
            enumerador += 1
            print()


# Menu
while True:
    print("\n Bienvenido a la biblioteca virtual")
    print("1. Agregar libro a la biblioteca")
    print("2. Mostrar lista de libros")
    print("3. Eliminar libro de la biblioteca")
    print("4. Salir")

    try:
        opcion = int(input("Ingresa una opción (1 - 4): "))

        match opcion:
            case 1:
                agregar_libro()
            case 2:
                mostrar()
            case 3:
                eliminar()
            case 4:
                print("Ha salido del programa")
                break
            case _:
                print("Opción inválida, intente de nuevo")

    except ValueError:
        print("Ha ingresado un dato inválido")

    except Exception as e:
        print("Error detectado", e)













