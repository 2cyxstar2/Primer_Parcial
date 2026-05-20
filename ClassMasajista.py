#clase y sus atributos
class Masajista:
    def __init__(self, nombre, apellido, edad, titulacion, años_experiencia):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.titulacion = titulacion
        self.años_experiencia = años_experiencia

#Metodos
    def concentracion (self):
        print (f"\n{self.nombre} {self.apellido} esta concentrando su energia para dar un buen masaje\n")

    def dar_masaje (self):
        print(f"\n{self.nombre} {self.apellido} esta dando un masaje con {self.años_experiencia} años de experiencia a los jugadores\n")

#Registro
masajista_1 = Masajista("Ana", "Gomez", 35, "Fisioterapia", 10)

#Llamado de metodos
masajista_1.concentracion()
masajista_1.dar_masaje()