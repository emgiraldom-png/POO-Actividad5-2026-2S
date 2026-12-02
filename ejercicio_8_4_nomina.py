"""
Ejercicio 8.4 - Cuadros de diálogo (Bermón, pág. 517) con interfaz gráfica.
Programa de nómina con barra de menús:
- Agregar empleado: ventana para ingresar nombre, apellidos, cargo (lista),
  género (selección), salario por día, días trabajados (1 a 31), otros ingresos,
  pagos por salud y aporte a pensiones.
- Calcular nómina: tabla con nombre, apellidos y sueldo de cada empleado y el total.
- Guardar archivo: pide una carpeta y genera "Nómina.txt".

Salario mensual = días trabajados * salario por día + otros ingresos
                  - pagos por salud - aporte pensiones

Autor: Emmanuel Giraldo Monsalve
"""
import os
import tkinter as tk
from enum import Enum
from tkinter import filedialog, messagebox, ttk


class TipoCargo(Enum):
    DIRECTIVO = "Directivo"
    ESTRATEGICO = "Estratégico"
    OPERATIVO = "Operativo"


class TipoGenero(Enum):
    MASCULINO = "Masculino"
    FEMENINO = "Femenino"


class Empleado:
    def __init__(self, nombre: str, apellidos: str, cargo: TipoCargo, genero: TipoGenero,
                 salario_dia: float, dias_trabajados: int, otros_ingresos: float,
                 pagos_salud: float, aporte_pensiones: float):
        self.nombre = nombre
        self.apellidos = apellidos
        self.cargo = cargo
        self.genero = genero
        self.salario_dia = salario_dia
        self.dias_trabajados = dias_trabajados
        self.otros_ingresos = otros_ingresos
        self.pagos_salud = pagos_salud
        self.aporte_pensiones = aporte_pensiones

    def calcular_nomina(self) -> float:
        return (self.dias_trabajados * self.salario_dia + self.otros_ingresos
                - self.pagos_salud - self.aporte_pensiones)


class ListaEmpleados:
    def __init__(self):
        self.lista = []

    def agregar_empleado(self, empleado: Empleado) -> None:
        self.lista.append(empleado)

    def calcular_total_nomina(self) -> float:
        return sum(e.calcular_nomina() for e in self.lista)

    def obtener_matriz(self) -> list:
        return [[e.nombre, e.apellidos, f"${e.calcular_nomina():,.0f}"] for e in self.lista]

    def convertir_texto(self) -> str:
        lineas = []
        for e in self.lista:
            lineas.append(f"Nombre = {e.nombre}\nApellidos = {e.apellidos}\nCargo = {e.cargo.value}\n"
                          f"Género = {e.genero.value}\nSalario por día = {e.salario_dia:,.0f}\n"
                          f"Días trabajados = {e.dias_trabajados}\nOtros ingresos = {e.otros_ingresos:,.0f}\n"
                          f"Pagos por salud = {e.pagos_salud:,.0f}\nAporte pensiones = {e.aporte_pensiones:,.0f}\n"
                          f"Salario mensual = {e.calcular_nomina():,.0f}\n")
        lineas.append(f"Total nómina = {self.calcular_total_nomina():,.0f}")
        return "\n".join(lineas)

    def guardar(self, carpeta: str) -> str:
        ruta = os.path.join(carpeta, "Nómina.txt")
        with open(ruta, "w", encoding="utf-8") as archivo:
            archivo.write(self.convertir_texto())
        return ruta


class VentanaAgregarEmpleado(tk.Toplevel):
    CAMPOS_NUMERICOS = ["Salario por día", "Otros ingresos", "Pagos por salud", "Aporte pensiones"]

    def __init__(self, padre, lista: ListaEmpleados):
        super().__init__(padre)
        self.lista = lista
        self.title("Agregar empleado")
        self.resizable(False, False)
        self.entradas = {}
        fila = 0
        for etiqueta in ["Nombre", "Apellidos"]:
            tk.Label(self, text=f"{etiqueta}:").grid(row=fila, column=0, sticky="w", padx=10, pady=3)
            self.entradas[etiqueta] = tk.Entry(self, width=24)
            self.entradas[etiqueta].grid(row=fila, column=1, padx=10, pady=3, sticky="w")
            fila += 1
        tk.Label(self, text="Cargo:").grid(row=fila, column=0, sticky="nw", padx=10, pady=3)
        self.cargo = tk.Listbox(self, height=3, exportselection=False, width=24)
        for c in TipoCargo:
            self.cargo.insert(tk.END, c.value)
        self.cargo.grid(row=fila, column=1, padx=10, pady=3, sticky="w")
        fila += 1
        tk.Label(self, text="Género:").grid(row=fila, column=0, sticky="w", padx=10, pady=3)
        self.genero = tk.StringVar(value="")
        marco = tk.Frame(self)
        marco.grid(row=fila, column=1, sticky="w", padx=6)
        for g in TipoGenero:
            tk.Radiobutton(marco, text=g.value, variable=self.genero, value=g.name).pack(side="left")
        fila += 1
        tk.Label(self, text="Días trabajados:").grid(row=fila, column=0, sticky="w", padx=10, pady=3)
        self.dias = tk.Spinbox(self, from_=1, to=31, width=6)
        self.dias.grid(row=fila, column=1, padx=10, pady=3, sticky="w")
        fila += 1
        for etiqueta in self.CAMPOS_NUMERICOS:
            tk.Label(self, text=f"{etiqueta}:").grid(row=fila, column=0, sticky="w", padx=10, pady=3)
            self.entradas[etiqueta] = tk.Entry(self, width=24)
            self.entradas[etiqueta].grid(row=fila, column=1, padx=10, pady=3, sticky="w")
            fila += 1
        botones = tk.Frame(self)
        botones.grid(row=fila, column=0, columnspan=2, pady=10)
        tk.Button(botones, text="Agregar", bg="#4CAF50", fg="white", command=self.agregar).pack(side="left", padx=5)
        tk.Button(botones, text="Limpiar", command=self.limpiar).pack(side="left", padx=5)

    def agregar(self):
        nombre = self.entradas["Nombre"].get().strip()
        apellidos = self.entradas["Apellidos"].get().strip()
        if not nombre or not apellidos or not self.cargo.curselection() or not self.genero.get():
            messagebox.showwarning("Datos incompletos", "Ingrese nombre, apellidos, cargo y género.", parent=self)
            return
        try:
            numeros = [float(self.entradas[c].get()) for c in self.CAMPOS_NUMERICOS]
            dias = int(self.dias.get())
            if not 1 <= dias <= 31 or any(n < 0 for n in numeros):
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Los valores numéricos no son válidos.", parent=self)
            return
        cargo = list(TipoCargo)[self.cargo.curselection()[0]]
        empleado = Empleado(nombre, apellidos, cargo, TipoGenero[self.genero.get()],
                            numeros[0], dias, numeros[1], numeros[2], numeros[3])
        self.lista.agregar_empleado(empleado)
        messagebox.showinfo("Mensaje", f"El empleado {nombre} {apellidos} ha sido agregado.", parent=self)
        self.limpiar()

    def limpiar(self):
        for e in self.entradas.values():
            e.delete(0, tk.END)
        self.cargo.selection_clear(0, tk.END)
        self.genero.set("")
        self.dias.delete(0, tk.END)
        self.dias.insert(0, "1")


class VentanaNomina(tk.Toplevel):
    def __init__(self, padre, lista: ListaEmpleados):
        super().__init__(padre)
        self.title("Nómina")
        self.resizable(False, False)
        tabla = ttk.Treeview(self, columns=("n", "a", "s"), show="headings", height=8)
        for col, texto, ancho in [("n", "Nombre", 120), ("a", "Apellidos", 140), ("s", "Sueldo", 120)]:
            tabla.heading(col, text=texto)
            tabla.column(col, width=ancho, anchor="e" if col == "s" else "w")
        for fila in lista.obtener_matriz():
            tabla.insert("", tk.END, values=fila)
        tabla.pack(padx=10, pady=10)
        tk.Label(self, text=f"Total nómina: ${lista.calcular_total_nomina():,.0f}",
                 font=("Arial", 11, "bold")).pack(pady=(0, 12))


class VentanaPrincipal:
    def __init__(self, raiz: tk.Tk):
        self.raiz = raiz
        self.lista = ListaEmpleados()
        raiz.title("Nómina")
        raiz.geometry("420x220")
        barra = tk.Menu(raiz)
        menu = tk.Menu(barra, tearoff=0)
        menu.add_command(label="Agregar empleado", command=self.agregar_empleado)
        menu.add_command(label="Calcular nómina", command=self.calcular_nomina)
        menu.add_separator()
        menu.add_command(label="Guardar archivo", command=self.guardar_archivo)
        barra.add_cascade(label="Nómina", menu=menu)
        raiz.config(menu=barra)
        self.menu = menu
        tk.Label(raiz, text="Sistema de nómina", font=("Arial", 16, "bold")).pack(pady=(50, 6))
        tk.Label(raiz, text="Use el menú «Nómina» para agregar empleados,\ncalcular la nómina o guardarla.").pack()

    def agregar_empleado(self):
        return VentanaAgregarEmpleado(self.raiz, self.lista)

    def calcular_nomina(self):
        if not self.lista.lista:
            messagebox.showwarning("Sin empleados", "Aún no se han agregado empleados.")
            return None
        return VentanaNomina(self.raiz, self.lista)

    def guardar_archivo(self, carpeta: str = None):
        if not self.lista.lista:
            messagebox.showwarning("Sin empleados", "Aún no se han agregado empleados.")
            return
        carpeta = carpeta or filedialog.askdirectory(title="Carpeta donde guardar Nómina.txt")
        if not carpeta:
            return
        try:
            ruta = self.lista.guardar(carpeta)
        except OSError:
            messagebox.showerror("Error", "No se pudo guardar el archivo.")
            return
        messagebox.showinfo("Archivo guardado", f"Se generó el archivo:\n{ruta}")


def main():
    raiz = tk.Tk()
    VentanaPrincipal(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    main()
