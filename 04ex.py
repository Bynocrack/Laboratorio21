class Libro:
    def __init__(self, titulo, autor, año: int):
        self.titulo = titulo
        self.autor = autor
        self.año = año
        self.disponibilidad = True
    
    def consultarDisponibilidad(self):
        if self.disponibilidad:
            return "disponible"
        
        else:
            return "no disponible"
        
    def prestar(self):
        if self.disponibilidad:
            self.disponibilidad = False
            print("Libro prestado")
        else:
            print("El libro no se encuentra disponible")
        
    def devolver(self):
        if self.disponibilidad:
            print("El libro ya se encuentra en la biblioteca")
        else:
            self.disponibilidad = True
            print("Libro devuelto")

class Biblioteca:
    def __init__(self):
        self.libros = []
    
    def agregarLibro(self):
        while True:
            try:
                tipo = input("Es un libro digital o fisico? (d/F): ").lower()[0]
                titulo = input("Digite el titulo del libro: ")
                autor = input("Digite el nombre del autor del libro: ")
                año = int(input("Digite el año de publicacion del libro: "))
                if tipo == "d":
                    formato = input("Digite el formato del libro: ")
                    tamaño = int(input("Digite el tamaño del libro (en MB): "))
                    self.libros.append(LibroDigital(titulo, autor, año, formato, tamaño))
                    return
                self.libros.append(Libro(titulo, autor, año))
                return
            except TypeError as e:
                print("Ese no es un número válido: ", e)
            except Exception as e:
                print("Ocurrio un error al añadir el libro", e)
    
    def listarLibros(self):
        for libro in self.libros:
            print(f"{libro.titulo} \t: {libro.consultarDisponibilidad()}")

    def buscarPorAutor(self):
        autor = input("Digite el nombre del autor: ").lower()
        resultados = []
        for libro in self.libros:
            if libro.autor.lower() == autor:
                resultados.append(libro)
        
        if len(resultados) == 0:
            print("No se encontro ningun libro con ese autor")
        else:
            print("Libros encontrados:")
            for libro in resultados:
                print(f"{libro.titulo}\t{libro.año}\t{libro.consultarDisponibilidad()}")
    
    def buscarPorTitulo(self):
        titulo = input("Digite el titulo del libro: ").lower()
        for libro in self.libros:
            if libro.titulo.lower() == titulo:
                return libro
        return None
    
    def prestarLibro(self):
        libro = self.buscarPorTitulo()
        if libro == None:
            print("No se encontro el libro")
            return
        
        if libro.disponibilidad == False:
            print("Ese libro no esta disponible")
            return
        
        libro.prestar()

class LibroDigital(Libro):
    def __init__(self, titulo, autor, año: int, formato, tamañoMB: int):
        super().__init__(titulo, autor, año)
        self.formato = formato
        self.tamañoMB = tamañoMB

    def prestar(self):
        print("Libro descargado")

biblioteca = Biblioteca()
for i in range(5):
    biblioteca.agregarLibro()

biblioteca.listarLibros()
for i in range(7):
    biblioteca.prestarLibro()

biblioteca.buscarPorAutor()