#De las 10 clases hechas en el ejercicio de draw.io programar 5 en 5 archivos .py, deben incluir: sus parametros correspondientes (5 parametros por clase), 1 metodo de ejecucion cada uno, sus registros o instancias y un llamado al metodo de ejecucion. Las clases seleccionadas son las siguientes: Futbolista, Masajista, Entrenador, Equipo, Taquillero. esto ya que el tema central era la liga de futbol pero esos 5 fueron las clases seleccionadas a programar. realizar la clase correspondiente(en el siguiente comentario se indica cual es) individualmente una por archivo.
#class taquillero. Atributos: nombre, apellido, salario, horario y dias de trabajo, cantidad de boletos a vender. Metodos: Vender boletos, Contar boletos disponibles. Registro: Carlos, Lopez, 8000, 9am-5pm Lunes a Viernes, 100. Llamado al metodo: Vender boletos y Contar boletos.
#clase y sus atributos
class Taquillero:
    def __init__(self, nombre, apellido, salario, horario_dias_trabajo, cantidad_boletos_vender):
        self.nombre = nombre
        self.apellido = apellido
        self.salario = salario
        self.horario_dias_trabajo = horario_dias_trabajo
        self.cantidad_boletos_vender = cantidad_boletos_vender

#Metodos
    def vender_boletos (self):
        print (f"\n{self.nombre} {self.apellido} esta vendiendo boletos, cantidad de boletos a vender: {self.cantidad_boletos_vender}\n")

    def contar_boletos_disponibles (self):
        print(f"\n{self.nombre} {self.apellido} esta contando los boletos disponibles, cantidad de boletos disponibles: {self.cantidad_boletos_vender - boletos_vendidos}\n")

#Registro
taquillero_1 = Taquillero("Carlos", "Lopez", 8000, "9am-5pm Lunes a Viernes", 100)
boletos_vendidos = 30

#Llamado de metodos
taquillero_1.vender_boletos()
taquillero_1.contar_boletos_disponibles()