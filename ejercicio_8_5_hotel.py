"""
Ejercicio 8.5 - Gestión de contenidos / layouts (Bermón, pág. 546) con interfaz gráfica.
Gestión del ingreso y la salida de huéspedes de un hotel de diez habitaciones:
las habitaciones 1 a 5 cuestan $120.000 por día y las 6 a 10, $160.000.

Menú:
- Consultar habitaciones: muestra las diez habitaciones y su estado; al elegir una
  disponible se registra la fecha de ingreso y los datos del huésped (obligatorios).
- Salida de huéspedes: pide el número de habitación ocupada y la fecha de salida
  (posterior a la de ingreso); calcula los días de alojamiento y el total a pagar, y
  al registrar la salida la habitación queda disponible.

Layouts usados: grid (formularios y cuadrícula de habitaciones) y pack (ventana principal).

Autor: Emmanuel Giraldo Monsalve
"""
import tkinter as tk
from datetime import datetime, date
from tkinter import messagebox

FORMATO_FECHA = "%d/%m/%Y"


class Huesped:
    def __init__(self, nombres: str, apellidos: str, documento_identidad: int, fecha_ingreso: date):
        self.nombres = nombres
        self.apellidos = apellidos
        self.documento_identidad = documento_identidad
        self.fecha_ingreso = fecha_ingreso
        self.fecha_salida = None

    def set_fecha_salida(self, fecha: date) -> None:
        if fecha <= self.fecha_ingreso:
            raise ValueError("La fecha de salida debe ser mayor a la fecha de ingreso.")
        self.fecha_salida = fecha

    def obtener_dias_alojamiento(self) -> int:
        return (self.fecha_salida - self.fecha_ingreso).days


class Habitacion:
    def __init__(self, numero_habitacion: int, precio_dia: float):
        self.numero_habitacion = numero_habitacion
        self.precio_dia = precio_dia
        self.disponible = True
        self.huesped = None

    def ocupar(self, huesped: Huesped) -> None:
        self.huesped = huesped
        self.disponible = False

    def liberar(self) -> None:
        self.huesped = None
        self.disponible = True

    def calcular_total(self) -> float:
        return self.huesped.obtener_dias_alojamiento() * self.precio_dia


class Hotel:
    def __init__(self):
        self.habitaciones = [Habitacion(n, 120_000 if n <= 5 else 160_000) for n in range(1, 11)]

    def buscar_habitacion(self, numero: int) -> Habitacion:
        if not 1 <= numero <= 10:
            raise ValueError("El número de habitación debe estar entre 1 y 10.")
        return self.habitaciones[numero - 1]

    def buscar_habitacion_ocupada(self, numero: int) -> Habitacion:
        habitacion = self.buscar_habitacion(numero)
        if habitacion.disponible:
            raise ValueError(f"La habitación {numero} no está ocupada.")
        return habitacion


def leer_fecha(texto: str) -> date:
    try:
        return datetime.strptime(texto.strip(), FORMATO_FECHA).date()
    except ValueError:
        raise ValueError("La fecha debe tener el formato DD/MM/AAAA.") from None


# ------------------------------------------------------------------ ventanas
class VentanaHabitaciones(tk.Toplevel):
    def __init__(self, padre, hotel: Hotel):
        super().__init__(padre)
        self.hotel = hotel
        self.title("Habitaciones")
        self.resizable(False, False)
        cuadricula = tk.Frame(self, padx=10, pady=10)
        cuadricula.pack()
        for i, h in enumerate(hotel.habitaciones):
            color = "#c8e6c9" if h.disponible else "#ffcdd2"
            estado = "Disponible" if h.disponible else "No disponible"
            tk.Label(cuadricula, text=f"Habitación {h.numero_habitacion}\n${h.precio_dia:,.0f}/día\n{estado}",
                     bg=color, width=14, height=4, relief="ridge").grid(row=i // 5, column=i % 5, padx=4, pady=4)
        fila = tk.Frame(self)
        fila.pack(pady=(0, 12))
        tk.Label(fila, text="Número de habitación a ocupar:").pack(side="left")
        self.numero = tk.Entry(fila, width=6)
        self.numero.pack(side="left", padx=5)
        tk.Button(fila, text="Seleccionar", command=self.seleccionar).pack(side="left")

    def seleccionar(self):
        try:
            habitacion = self.hotel.buscar_habitacion(int(self.numero.get()))
        except ValueError:
            messagebox.showerror("Error", "Ingrese un número de habitación entre 1 y 10.", parent=self)
            return None
        if not habitacion.disponible:
            messagebox.showerror("Error", f"La habitación {habitacion.numero_habitacion} está ocupada.", parent=self)
            return None
        self.destroy()
        return VentanaIngreso(self.master, habitacion)


class VentanaIngreso(tk.Toplevel):
    def __init__(self, padre, habitacion: Habitacion):
        super().__init__(padre)
        self.habitacion = habitacion
        self.title(f"Ingreso - Habitación {habitacion.numero_habitacion}")
        self.resizable(False, False)
        self.campos = {}
        etiquetas = ["Fecha de ingreso (DD/MM/AAAA)", "Nombres", "Apellidos", "Documento de identidad"]
        for i, etiqueta in enumerate(etiquetas):
            tk.Label(self, text=f"{etiqueta}:").grid(row=i, column=0, sticky="w", padx=10, pady=4)
            e = tk.Entry(self, width=24)
            e.grid(row=i, column=1, padx=10, pady=4)
            self.campos[etiqueta] = e
        self.campos[etiquetas[0]].insert(0, date.today().strftime(FORMATO_FECHA))
        tk.Button(self, text="Registrar ingreso", bg="#4CAF50", fg="white", command=self.registrar) \
            .grid(row=4, column=0, columnspan=2, pady=10)

    def registrar(self):
        valores = {k: e.get().strip() for k, e in self.campos.items()}
        if not all(valores.values()):
            messagebox.showwarning("Campos obligatorios", "Todos los campos son obligatorios.", parent=self)
            return
        try:
            fecha = leer_fecha(valores["Fecha de ingreso (DD/MM/AAAA)"])
            documento = int(valores["Documento de identidad"])
            if any(c.isdigit() for c in valores["Nombres"] + valores["Apellidos"]):
                raise ValueError("Los nombres y apellidos no pueden tener números.")
        except ValueError as e:
            mensaje = str(e) if "invalid literal" not in str(e) else "El documento debe ser numérico."
            messagebox.showerror("Error de validación", mensaje, parent=self)
            return
        self.habitacion.ocupar(Huesped(valores["Nombres"], valores["Apellidos"], documento, fecha))
        messagebox.showinfo("Registro exitoso",
                            f"Huésped registrado en la habitación {self.habitacion.numero_habitacion}.", parent=self)
        self.destroy()


class VentanaSalida(tk.Toplevel):
    def __init__(self, padre, habitacion: Habitacion):
        super().__init__(padre)
        self.habitacion = habitacion
        h = habitacion.huesped
        self.title(f"Salida - Habitación {habitacion.numero_habitacion}")
        self.resizable(False, False)
        datos = (f"Habitación: {habitacion.numero_habitacion}  (${habitacion.precio_dia:,.0f}/día)\n"
                 f"Huésped: {h.nombres} {h.apellidos}  —  Doc. {h.documento_identidad}\n"
                 f"Fecha de ingreso: {h.fecha_ingreso.strftime(FORMATO_FECHA)}")
        tk.Label(self, text=datos, justify="left").grid(row=0, column=0, columnspan=3, sticky="w", padx=10, pady=8)
        tk.Label(self, text="Fecha de salida (DD/MM/AAAA):").grid(row=1, column=0, sticky="w", padx=10)
        self.fecha = tk.Entry(self, width=14)
        self.fecha.grid(row=1, column=1, sticky="w")
        tk.Button(self, text="Validar fecha", command=self.validar_fecha).grid(row=1, column=2, padx=8)
        self.boton_calcular = tk.Button(self, text="Calcular", state="disabled", command=self.calcular)
        self.boton_calcular.grid(row=2, column=0, pady=8)
        self.boton_salida = tk.Button(self, text="Registrar salida", state="disabled", bg="#1f3b63", fg="white",
                                      command=self.registrar_salida)
        self.boton_salida.grid(row=2, column=1, columnspan=2, pady=8)
        self.resultado = tk.Label(self, text="", font=("Arial", 10, "bold"), justify="left")
        self.resultado.grid(row=3, column=0, columnspan=3, sticky="w", padx=10, pady=(0, 10))

    def validar_fecha(self):
        try:
            self.habitacion.huesped.set_fecha_salida(leer_fecha(self.fecha.get()))
        except ValueError as e:
            self.boton_calcular.config(state="disabled")
            messagebox.showerror("Fecha no válida", str(e), parent=self)
            return
        self.boton_calcular.config(state="normal")  # se habilita solo con una fecha correcta

    def calcular(self):
        dias = self.habitacion.huesped.obtener_dias_alojamiento()
        self.resultado.config(text=f"Días de alojamiento: {dias}\nTotal a pagar: ${self.habitacion.calcular_total():,.0f}")
        self.boton_salida.config(state="normal")

    def registrar_salida(self):
        numero = self.habitacion.numero_habitacion
        self.habitacion.liberar()
        messagebox.showinfo("Salida registrada", f"La habitación {numero} quedó disponible.", parent=self)
        self.destroy()


class VentanaPrincipal:
    def __init__(self, raiz: tk.Tk):
        self.raiz = raiz
        self.hotel = Hotel()
        raiz.title("Hotel")
        raiz.geometry("420x220")
        barra = tk.Menu(raiz)
        menu = tk.Menu(barra, tearoff=0)
        menu.add_command(label="Consultar habitaciones", command=self.consultar)
        menu.add_command(label="Salida de huéspedes", command=self.salida)
        barra.add_cascade(label="Hotel", menu=menu)
        raiz.config(menu=barra)
        tk.Label(raiz, text="Hotel UNAL", font=("Arial", 18, "bold")).pack(pady=(45, 6))
        tk.Label(raiz, text="Use el menú «Hotel» para registrar el ingreso\no la salida de los huéspedes.").pack()

    def consultar(self):
        return VentanaHabitaciones(self.raiz, self.hotel)

    def salida(self, numero: str = None):
        if numero is None:
            from tkinter import simpledialog
            numero = simpledialog.askstring("Salida de huéspedes", "Número de la habitación a entregar:",
                                            parent=self.raiz)
            if numero is None:
                return None
        try:
            habitacion = self.hotel.buscar_habitacion_ocupada(int(numero))
        except ValueError as e:
            mensaje = str(e) if "invalid literal" not in str(e) else "Ingrese un número de habitación válido."
            messagebox.showerror("Error", mensaje)
            return None
        return VentanaSalida(self.raiz, habitacion)


def main():
    raiz = tk.Tk()
    VentanaPrincipal(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    main()
