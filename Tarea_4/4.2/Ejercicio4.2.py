import tkinter as tk
from tkinter import ttk, messagebox
import pygame
import math
import threading
import time

# ================== CLASE BARCO ==================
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
        if self.numeroMunicion > 0:
            self.numeroMunicion -= 1
            print(f"{self.nombre} ha disparado.")
            return True
        else:
            print(f"{self.nombre} no tiene munición.")
            return False

    def Velocidad(self, nueva_velocidad):
        self.velocidad = nueva_velocidad

    def Rumbo(self, nuevo_rumbo):
        self.rumbo = nuevo_rumbo

    def mover(self):
        # Calcula el movimiento según velocidad y rumbo
        rad = math.radians(self.rumbo)
        self.posicionX += math.cos(rad) * self.velocidad / 10
        self.posicionY += math.sin(rad) * self.velocidad / 10


# ================== CLASE INTERFAZ ==================
class SimuladorBarcos:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Barcos de Cristóbal Colón")

        # Inicializar pygame para el sonido
        pygame.mixer.init()
        try:
            pygame.mixer.music.load("fondo.mp3")   # Música de fondo
            pygame.mixer.music.play(-1)
        except:
            print("No se encontró el archivo fondo.mp3")

        self.sonido_disparo = None
        try:
            self.sonido_disparo = pygame.mixer.Sound("disparo.wav")
        except:
            print("No se encontró el archivo disparo.wav")

        # Lista de barcos
        self.barcos = [
            Barco("La Niña", 100, 100, 5, 90, 5),
            Barco("La Pinta", 200, 150, 4, 45, 4),
            Barco("La Santa María", 300, 200, 6, 180, 6)
        ]

        # Canvas para dibujar
        self.canvas = tk.Canvas(root, width=600, height=400, bg="lightblue")
        self.canvas.pack(pady=10)

        # Selector de barco
        self.barco_seleccionado = tk.StringVar()
        self.selector = ttk.Combobox(root, textvariable=self.barco_seleccionado,
                                     values=[b.nombre for b in self.barcos])
        self.selector.current(0)
        self.selector.pack()

        # Botones de control
        frame = tk.Frame(root)
        frame.pack(pady=10)

        tk.Button(frame, text="Aumentar velocidad", command=self.aumentar_velocidad).grid(row=0, column=0, padx=5)
        tk.Button(frame, text="Reducir velocidad", command=self.reducir_velocidad).grid(row=0, column=1, padx=5)
        tk.Button(frame, text="Cambiar rumbo", command=self.cambiar_rumbo).grid(row=0, column=2, padx=5)
        tk.Button(frame, text="Disparar", command=self.disparar).grid(row=0, column=3, padx=5)
        tk.Button(frame, text="Nuevo barco", command=self.crear_barco).grid(row=0, column=4, padx=5)

        # Iniciar movimiento en un hilo separado
        self.animacion = threading.Thread(target=self.mover_barcos)
        self.animacion.daemon = True
        self.animacion.start()

        self.actualizar_canvas()

    def get_barco_actual(self):
        nombre = self.barco_seleccionado.get()
        for b in self.barcos:
            if b.nombre == nombre:
                return b
        return None

    def aumentar_velocidad(self):
        b = self.get_barco_actual()
        if b:
            b.velocidad = min(b.velocidad + 1, 20)

    def reducir_velocidad(self):
        b = self.get_barco_actual()
        if b:
            b.velocidad = max(b.velocidad - 1, 0)

    def cambiar_rumbo(self):
        b = self.get_barco_actual()
        if b:
            b.rumbo = (b.rumbo + 45) % 360

    def disparar(self):
        b = self.get_barco_actual()
        if b and b.disparar():
            if self.sonido_disparo:
                self.sonido_disparo.play()

    def crear_barco(self):
        # Ventana emergente para crear barco
        ventana = tk.Toplevel(self.root)
        ventana.title("Nuevo Barco")

        tk.Label(ventana, text="Nombre:").grid(row=0, column=0)
        nombre = tk.Entry(ventana)
        nombre.grid(row=0, column=1)

        tk.Label(ventana, text="Munición:").grid(row=1, column=0)
        municion = tk.Entry(ventana)
        municion.grid(row=1, column=1)

        def guardar():
            try:
                nuevo = Barco(nombre.get(), 50, 50, 5, 90, int(municion.get()))
                self.barcos.append(nuevo)
                self.selector["values"] = [b.nombre for b in self.barcos]
                messagebox.showinfo("Éxito", "Barco creado correctamente.")
                ventana.destroy()
            except:
                messagebox.showerror("Error", "Datos inválidos.")

        tk.Button(ventana, text="Guardar", command=guardar).grid(row=2, column=0, columnspan=2, pady=5)

    def mover_barcos(self):
        while True:
            for b in self.barcos:
                b.mover()
            self.actualizar_canvas()
            time.sleep(0.1)

    def actualizar_canvas(self):
        self.canvas.delete("all")
        for b in self.barcos:
            x, y = b.posicionX, b.posicionY
            self.canvas.create_polygon(x, y, x-10, y+20, x+10, y+20, fill="navy")
            self.canvas.create_text(x, y-10, text=b.nombre, fill="white")

# ================== EJECUCIÓN PRINCIPAL ==================
if __name__ == "__main__":
    root = tk.Tk()
    app = SimuladorBarcos(root)
    root.mainloop()
