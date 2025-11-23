class GeneradorDiamantesFreeFire:
    
    def __init__(self, cantidad_diamantes):
        self.cantidad_diamantes = cantidad_diamantes
        self.usuario_id = None
        self.opciones = {
            1: "Generar diamantes",
            2: "Ver cantidad de diamantes",
            3: "Salir"
        }

    def iniciar(self):
        self.solicitar_id_usuario()  # ← NUEVO
        self.mostrar_bienvenida()
        while True:
            self.mostrar_opciones()
            eleccion = self.obtener_opcion_usuario()
            self.ejecutar_opcion(eleccion)

    def solicitar_id_usuario(self):
        while True:
            id_ingresada = input("Ingresa tu ID de usuario: ")
            if id_ingresada.isdigit():
                self.usuario_id = id_ingresada
                break
            else:
                print("La ID debe contener solo números. Intenta de nuevo.\n")

    def mostrar_bienvenida(self):
        print("\nBienvenido al Generador de Diamantes de Free Fire")
        print(f"ID registrada: {self.usuario_id}\n")

    def mostrar_opciones(self):
        print("Selecciona una opción:")
        for key, value in self.opciones.items():
            print(f"{key}. {value}")

    def obtener_opcion_usuario(self):
        while True:
            try:
                opcion = int(input("Ingresa el número de la opción: "))
                if opcion in self.opciones:
                    return opcion
                else:
                    print("Opción no válida. Por favor, intenta de nuevo.")
            except ValueError:
                print("Entrada no válida. Por favor, ingresa un número.")

    def ejecutar_opcion(self, eleccion):
        if eleccion == 1:
            self.generar_diamantes()
        elif eleccion == 2:
            self.mostrar_cantidad_diamantes()
        elif eleccion == 3:
            print("Saliendo del generador... Hasta luego!")
            exit()

    def generar_diamantes(self):
        print(f"¡Has generado {self.cantidad_diamantes} diamantes para la ID {self.usuario_id}!")

    def mostrar_cantidad_diamantes(self):
        print(f"Tienes un total de {self.cantidad_diamantes} diamantes.")

# Ejecutar generador de diamantes 
if __name__ == "__main__":
    cantidad_inicial = 100
    generador = GeneradorDiamantesFreeFire(cantidad_inicial)
    generador.iniciar()
