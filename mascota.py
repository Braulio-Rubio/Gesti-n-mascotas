# Clase Mascota que representa una mascota

class Mascota:
    # Método constructor con atributos
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método para mostrar la información de la mascota
    def mostrar_informacion(self):
        print("\n--- Información de la Mascota ---")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    # Método para representar el sonido de la mascota
    def hacer_sonido(self):
        print(self.nombre, "está haciendo un sonido.")