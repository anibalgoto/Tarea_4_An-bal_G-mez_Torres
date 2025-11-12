class Barco:
    def __init__(self, nombre, posicionX, posicionY, velocidad, rumbo, numeroMunicion):
        self.nombre = nombre
        self.posicionX = posicionX
        self.posicionY = posicionY
        self.velocidad = velocidad
        self.rumbo = rumbo
        self.numeroMunicion = numeroMunicion

    def __str__(self):
        return (f"{self.nombre}: posición ({self.posicionX}, {self.posicionY}), "
                f"velocidad {self.velocidad} km/h, rumbo {self.rumbo}°, "
                f"munición {self.numeroMunicion}")

    def disparar(self):
        print(f"{self.nombre} ha disparado.")
        self.numeroMunicion -= 1

    def Velocidad(self, nueva_velocidad):
        self.velocidad = nueva_velocidad

    def Rumbo(self, nuevo_rumbo):
        self.rumbo = nuevo_rumbo

barco1 = Barco("La Niña", 10, 20, 15, 90, 5)
barco2 = Barco("La Pinta", 5, 10, 10, 180, 3)
barco3 = Barco("La Santa María", 0, 0, 8, 270, 2)

for barco in [barco1, barco2, barco3]:
    print("\nEstado inicial")
    print(barco)

    barco.disparar()
    barco.Velocidad(barco.velocidad + 2)
    barco.Rumbo((barco.rumbo + 45) % 360)

    print("\nEstado final")
    print(barco)