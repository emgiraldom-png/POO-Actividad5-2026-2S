# Universidad Nacional de Colombia - Sede Medellín

## Programación Orientada a Objetos 2026-2S

### Actividad 5 (individual, 20%)

- **Estudiante:** Emmanuel Giraldo Monsalve
- **Docente:** Walter Hugo Arboleda Mazo

Ejercicios 8.4 (cuadros de diálogo: nómina) y 8.5 (gestión de contenidos: hotel) del libro *Ejercicios de programación orientada a objetos con Java y UML* (Leonardo Bermón Angarita), hechos en Python con interfaz gráfica Tkinter.

| Archivo | Ejercicio | Clases |
|---|---|---|
| `ejercicio_8_4_nomina.py` | Ejercicio 8.4 — Cuadros de diálogo: nómina (pág. 517) | `VentanaPrincipal`, `VentanaAgregarEmpleado`, `VentanaNomina`, `ListaEmpleados`, `Empleado`, `TipoCargo`, `TipoGenero` |
| `ejercicio_8_5_hotel.py` | Ejercicio 8.5 — Gestión de contenidos: hotel (pág. 546) | `VentanaPrincipal`, `VentanaHabitaciones`, `VentanaIngreso`, `VentanaSalida`, `Hotel`, `Habitacion`, `Huesped` |

## Cómo ejecutar

```bash
python ejercicio_8_4_nomina.py
python ejercicio_8_5_hotel.py
```

`Nomina_ejemplo.txt` es un ejemplo del archivo que genera la opción «Guardar archivo».

## Interfaz de usuario

![Barra de menús](capturas/8_4_menu.png)
![Ventana para agregar empleado](capturas/8_4_agregar.png)
![Ventana principal](capturas/8_5_principal.png)
![Consulta de habitaciones](capturas/8_5_habitaciones.png)

## Diagramas

### Ejercicio 8.4 — Cuadros de diálogo: nómina (pág. 517)

```mermaid
classDiagram
    class VentanaPrincipal {
        - raiz: Tk
        - lista: ListaEmpleados
        - menu: Menu
        + agregar_empleado(): VentanaAgregarEmpleado
        + calcular_nomina(): VentanaNomina
        + guardar_archivo(carpeta: str = None): None
    }
    class VentanaAgregarEmpleado {
        - entradas: dict[str, Entry]
        - cargo: Listbox
        - genero: StringVar
        - dias: Spinbox
        + agregar(): None
        + limpiar(): None
    }
    class VentanaNomina {
        +VentanaNomina(padre, lista)
    }
    class ListaEmpleados {
        - lista: list[Empleado]
        + agregar_empleado(empleado): None
        + calcular_total_nomina(): float
        + obtener_matriz(): list
        + convertir_texto(): str
        + guardar(carpeta: str): str
    }
    class Empleado {
        - nombre: str
        - apellidos: str
        - salario_dia: float
        - dias_trabajados: int
        - otros_ingresos: float
        - pagos_salud: float
        - aporte_pensiones: float
        + calcular_nomina(): float
    }
    class TipoCargo {
        <<enumeration>>
        DIRECTIVO
        ESTRATEGICO
        OPERATIVO
    }
    class TipoGenero {
        <<enumeration>>
        MASCULINO
        FEMENINO
    }
    VentanaPrincipal --> ListaEmpleados : 1
    VentanaPrincipal ..> VentanaAgregarEmpleado : abre
    VentanaPrincipal ..> VentanaNomina : abre
    ListaEmpleados --> Empleado : 0..*
    Empleado --> TipoCargo : cargo
    Empleado --> TipoGenero : genero
```

![Casos de uso](diagramas/casos_uso_ejercicio_8_4_nomina.png)

### Ejercicio 8.5 — Gestión de contenidos: hotel (pág. 546)

```mermaid
classDiagram
    class VentanaPrincipal {
        - raiz: Tk
        - hotel: Hotel
        + consultar(): VentanaHabitaciones
        + salida(numero: str = None): VentanaSalida
    }
    class VentanaHabitaciones {
        - hotel: Hotel
        - numero: Entry
        + seleccionar(): VentanaIngreso
    }
    class VentanaIngreso {
        - habitacion: Habitacion
        - campos: dict[str, Entry]
        + registrar(): None
    }
    class VentanaSalida {
        - habitacion: Habitacion
        - fecha: Entry
        + validar_fecha(): None
        + calcular(): None
        + registrar_salida(): None
    }
    class Hotel {
        - habitaciones: list[Habitacion]
        + buscar_habitacion(numero: int): Habitacion
        + buscar_habitacion_ocupada(numero: int): Habitacion
    }
    class Habitacion {
        - numero_habitacion: int
        - precio_dia: float
        - disponible: bool
        + ocupar(huesped): None
        + liberar(): None
        + calcular_total(): float
    }
    class Huesped {
        - nombres: str
        - apellidos: str
        - documento_identidad: int
        - fecha_ingreso: date
        - fecha_salida: date
        + set_fecha_salida(fecha: date): None
        + obtener_dias_alojamiento(): int
    }
    VentanaPrincipal --> Hotel : 1
    VentanaPrincipal ..> VentanaHabitaciones : abre
    VentanaHabitaciones ..> VentanaIngreso : abre
    VentanaPrincipal ..> VentanaSalida : abre
    Hotel --> Habitacion : 10
    Habitacion --> Huesped : huesped 0..1
```

![Casos de uso](diagramas/casos_uso_ejercicio_8_5_hotel.png)

