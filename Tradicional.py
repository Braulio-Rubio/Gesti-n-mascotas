# Programa de gestión de mascotas usando Programación Tradicional

# Función para registrar los datos de la mascota
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = input("Ingrese la edad de la mascota: ")

    return nombre, especie, edad


# Función para mostrar la información de la mascota
def mostrar_informacion(nombre, especie, edad):
    print("\n--- Información de la Mascota ---")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")


# Programa principal
nombre, especie, edad = registrar_mascota()
mostrar_informacion(nombre, especie, edad)