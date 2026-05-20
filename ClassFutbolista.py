#clase y sus atributos
class Futbolista:
    def __init__(self, nombre, apellido, edad, dorsal, posicion):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.dorsal = dorsal
        self.posicion = posicion

#Metodos
    def jugar_partido (self):
        print (f"\n{self.nombre} {self.apellido} esta jugando un partido como {self.posicion}\n")

    def entrenar (self):
        print(f"\n{self.nombre} {self.apellido} esta entrenando con la casaca numero {self.dorsal}\n")

#Registro
jugador_1 = Futbolista("Lionel", "Messi", 39, 10, "Delantero")

#Llamado de metodos
jugador_1.jugar_partido()
jugador_1.entrenar()