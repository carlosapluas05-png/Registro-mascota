# Importamos la clase desde el otro archivo
from mascota import Mascota

# Creamos dos objetos (mascotas)
mascota1 = Mascota("Thor", "Perro", 4)
mascota2 = Mascota("Matilde", "Gato", 1)

# Usamos los métodos para ver la información
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()