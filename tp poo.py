class Turno:
    def __init__(self, paciente, fecha, hora):
        self.paciente = paciente
        self.fecha = fecha
        self.hora = hora

    def __str__(self):
        return f"Turno de {self.paciente} el {self.fecha} a las {self.hora}"


class Consultorio:
    def __init__(self, nombre_medico):
        self.nombre_medico = nombre_medico
        self.__turnos = []  #lista vacia

    #(modifica estado)
    def agregar_turno(self, paciente, fecha, hora):
        if not paciente.strip() or not fecha.strip() or not hora.strip():
            print("Datos inválidos. No se puede crear el turno.")
            return
        nuevo_turno = Turno(paciente, fecha, hora)
        self.__turnos.append(nuevo_turno)
        print(f"Turno agregado correctamente para {paciente}.")

    #(no modifica estado)
    def mostrar_turnos(self):
        if not self.__turnos:
            print("No hay turnos registrados.")
        else:
            print(f"Turnos del Dr./Dra. {self.nombre_medico}:")
            for i, turno in enumerate(self.__turnos, start=1):
                print(f"{i}. {turno}")

    #Método para eliminar un turno (modifica estado)
    def cancelar_turno(self, indice):
        if indice < 1 or indice > len(self.__turnos):
            print("Índice inválido. No existe ese turno.")
        else:
            eliminado = self.__turnos.pop(indice - 1)
            print(f"Turno de {eliminado.paciente} cancelado correctamente.")

#principal
def menu():
    consultorio = Consultorio("Fernández")
    while True:
        print("\nMENU DE TURNOS")
        print("1. Agregar turno")
        print("2. Mostrar turnos")
        print("3. Cancelar turno")
        print("4. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            paciente = input("Ingrese nombre del paciente: ")
            fecha = input("Ingrese fecha (dd/mm/aaaa): ")
            hora = input("Ingrese hora (hh:mm): ")
            consultorio.agregar_turno(paciente, fecha, hora)

        elif opcion == "2":
            consultorio.mostrar_turnos()

        elif opcion == "3":
            consultorio.mostrar_turnos()
            if input("¿Desea cancelar un turno? (s/n): ").lower() == "s":
                try:
                    indice = int(input("Ingrese número del turno a cancelar: "))
                    consultorio.cancelar_turno(indice)
                except ValueError:
                    print("Debe ingresar un número válido.")

        elif opcion == "4":
            print("Saliendo del sistema.")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

if __name__ == "__main__":
    menu()