class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def saludar(self):
        print(f"Hola, soy {self.nombre}")

    def mostrar_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")


mascota1 = Mascota("Luna", "Perro", 3)
mascota2 = Mascota("Michi", "Gato", 2)

mascota1.saludar()
mascota1.mostrar_info()

print()

mascota2.saludar()
mascota2.mostrar_info()