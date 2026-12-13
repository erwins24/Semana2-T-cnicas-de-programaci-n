class Libro:
    def __init__(self, titulo, autor, disponible=True):
        self.titulo = titulo
        self.autor = autor
        self.disponible = disponible

    def mostrar_info(self):
        estado = "Disponible" if self.disponible else "Prestado"
        print(f"Título: {self.titulo} | Autor: {self.autor} | Estado: {estado}")

    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f"Se ha prestado el libro '{self.titulo}'.")
        else:
            print(f"El libro '{self.titulo}' ya se encuentra prestado.")


libro1 = Libro("Cien años de soledad", "Gabriel García Márquez")
libro2 = Libro("El principito", "Antoine de Saint-Exupéry")


libro1.mostrar_info()
libro1.prestar()
libro1.mostrar_info()
libro1.prestar()  # Intento de prestarlo nuevamente cuando ya no está disponible

print("-" * 55)

libro2.mostrar_info()
libro2.prestar()
libro2.mostrar_info()