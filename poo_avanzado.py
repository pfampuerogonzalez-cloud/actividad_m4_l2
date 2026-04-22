class Autor:
    def __init__(self, nombre, pais):
        self.nombre = nombre
        self.pais = pais

class Editorial:
    def __init__(self, nombre, ciudad):
        self.nombre = nombre
        self.ciudad = ciudad

class Libro:
    def __init__(self, titulo, autor_obj, anio, nombre_editorial, ciudad_editorial):
        self._titulo = titulo
        self._anio_publicacion = anio
        self.autor = autor_obj
        self.editorial = Editorial(nombre_editorial, ciudad_editorial) #Composición 

#2. Métodos Accesadores y Mutadores 

    def get_titulo(self):
        return self._titulo

    def set_titulo(self, nuevo_titulo):
        self._titulo = nuevo_titulo

    def get_anio_publicacion(self):
        return self._anio_publicacion

    def set_anio_publicacion(self, nuevo_anio):
        self._anio_publicacion = nuevo_anio

 #3. Sobrecarga de Métodos

    def resumen(self, texto=None):
        if texto is None:
            print("Libro sin resumen disponible.")
        else:
            print(f"Resumen: {texto}")


    def mostrar_info(self):
        print(f"Información del Libro")
        print(f"Título: {self._titulo}")
        print(f"Año: {self._anio_publicacion}")
        print(f"Autor: {self.autor.nombre} (País: {self.autor.pais})")
        print(f"Editorial: {self.editorial.nombre} (Ciudad: {self.editorial.ciudad})")


# Objeto en el que se usa la colaboración
escritor = Autor("Antoine de Saint-Exupéry", "Francia")

# Objeto en el que se usa la composición
mi_libro = Libro("El principito", escritor, 1943, "Editorial Reynal & Hitchcock", "New York")


mi_libro.mostrar_info()

# Accesadores y Mutadores
mi_libro.set_titulo("El principito (Edición de lujo)")
print(f"Título modificado: {mi_libro.get_titulo()}")

# Sobrecarga del método resumen
mi_libro.resumen()
mi_libro.resumen("Cuento filosófico que narra el encuentro entre un aviador perdido en el Sahara y un pequeño príncipe de otro asteroide")