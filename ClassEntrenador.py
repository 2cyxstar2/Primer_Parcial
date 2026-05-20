#Clase y sus atributos.
class Entrenador:
    def __init__(self, id_federacion, nombre, apellido, edad, años_experiencia):
        self.id_federacion = id_federacion
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.años_experiencia = años_experiencia

#Metodos
    def dirigir_entrenamiento(self):
        print(f"\n{self.nombre} {self.apellido} está dirigiendo un entrenamiento con {self.años_experiencia} años de experiencia.\n")

    def dirigir_partido(self):
        print(f"\n{self.nombre} {self.apellido} está dirigiendo un partido con {self.años_experiencia} años de experiencia.\n")

#Registro
entrenador1 = Entrenador(12345, "Juan", "Perez", 50, 25)

#Llamado a sus metodos
entrenador1.dirigir_entrenamiento()
entrenador1.dirigir_partido()