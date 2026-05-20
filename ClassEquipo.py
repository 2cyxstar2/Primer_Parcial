#Clase y sus atributos.
class Equipo:
    def __init__(self, nombre, año_creacion, dueño, campeonatos_ganados, ciudad_origen, color_equipacion):
        self.nombre = nombre
        self.año_creacion = año_creacion
        self.dueño = dueño
        self.campeonatos_ganados = campeonatos_ganados
        self.ciudad_origen = ciudad_origen
        self.color_equipacion = color_equipacion

#metodos

    def nuevo_campeonato (self):
        print (f"\nCampeones de temporada, campeonatos alcuales: {self.campeonatos_ganados + 1}")

    def actualizacion_equipaciones (self):
        print (f"\nEquipaciones actualizadas, color de equipacion: {self.color_equipacion}\n")

#registros
equipo_1 = Equipo ("Guadalajara F.C", 1906, "Jorge Vergara", 12, "Guadalajara", "rojo con blanco")
color_equipaciones = "blanco con rojo"

#Llamado de funciones
equipo_1.nuevo_campeonato()
print (f"\nColor de equipacion: {color_equipaciones}")
equipo_1.actualizacion_equipaciones()