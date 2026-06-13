# Función para registrar los datos de la mascota
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))
    return nombre, especie, edad

# Función para mostrar la información de forma organizada
def mostrar_informacion(nombre, especie, edad):
    print("\n--- Información de la Mascota ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")

# Programa principal
if __name__ == "__main__":
    # Obtener datos
    nombre, especie, edad = registrar_mascota()
    # Mostrar datos
    mostrar_informacion(nombre, especie, edad)