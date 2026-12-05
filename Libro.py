class Libro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.leido = False

    def marcar_leido(self):
        self.leido = True
        print(f"'{self.titulo}' marcado como leído.")

    def mostrar_info(self):
        estado = "Leído" if self.leido else "No leído"
        print(f"Título: {self.titulo} | Autor: {self.autor} | Páginas: {self.paginas} | Estado: {estado}")


libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 471)
libro2 = Libro("El principito", "Antoine de Saint-Exupéry", 96)

libro1.mostrar_info()
libro1.marcar_leido()
libro1.mostrar_info()

print()

libro2.mostrar_info()
libro2.marcar_leido()
libro2.mostrar_info()