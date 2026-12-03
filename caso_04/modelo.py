from datetime import datetime
from pathlib import Path

CARPETA = Path(__file__).resolve().parent

class Viaje:
    def __init__(self, codigo, hora_salida, precio, asientos):
        self.codigo = str(codigo).strip()
        self.hora_salida = str(hora_salida).strip()
        self.precio = float(precio)
        self.asientos = int(asientos)

    def validar(self):
        errores = []
        if self.codigo == "" or "," in self.codigo or "|" in self.codigo:
            errores.append(("codigo", "Codigo obligatorio y sin comas"))
        if len(self.hora_salida) != 5 or self.hora_salida[2] != ":":
            errores.append(("hora", "La hora debe tener formato HH:MM"))
        else:
            hh, mm = self.hora_salida.split(":")
            if not (hh.isdigit() and mm.isdigit() and 0 <= int(hh) <= 23 and 0 <= int(mm) <= 59):
                errores.append(("hora", "La hora debe tener formato HH:MM"))
        if self.precio <= 0:
            errores.append(("precio", "El precio debe ser mayor a 0"))
        if self.asientos < 0:
            errores.append(("asientos", "Los asientos no pueden ser negativos"))
        return errores


class Boleto:
    def __init__(self, numero, codigo_viaje, cantidad, total, fecha, estado="Activo"):
        self.numero = int(numero)
        self.codigo_viaje = str(codigo_viaje).strip()
        self.cantidad = int(cantidad)
        self.total = float(total)
        self.fecha = fecha
        self.estado = estado


class Cooperativa:
    def __init__(self, archivo_viajes=None, archivo_boletos=None):
        self.archivo_viajes = Path(archivo_viajes) if archivo_viajes else CARPETA / "viajes.txt"
        self.archivo_boletos = Path(archivo_boletos) if archivo_boletos else CARPETA / "boletos.txt"
        self.viajes = []
        self.boletos = []
        self.cargar()

    def buscar_por_codigo(self, codigo):
        for v in self.viajes:
            if v.codigo.lower() == str(codigo).strip().lower():
                return v
        return None

    def registrar(self, viaje):
        if self.buscar_por_codigo(viaje.codigo) is not None:
            raise ValueError(f"Ya existe un viaje con el codigo {viaje.codigo}")
        self.viajes.append(viaje)
        self.guardar()

    def vender(self, codigo_viaje, cantidad):
        viaje = self.buscar_por_codigo(codigo_viaje)
        if viaje is None:
            raise ValueError("No existe un viaje con ese codigo")
        if int(cantidad) <= 0:
            raise ValueError("La cantidad debe ser mayor a 0")
        if int(cantidad) > 5:
            raise ValueError("Maximo 5 asientos por boleto")
        if viaje.asientos < int(cantidad):
            raise ValueError(f"No hay suficientes asientos. Disponibles: {viaje.asientos}")

        viaje.asientos -= int(cantidad)
        numero = len(self.boletos) + 1
        total = viaje.precio * int(cantidad)
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
        boleto = Boleto(numero, viaje.codigo, int(cantidad), total, fecha, "Activo")
        self.boletos.append(boleto)
        self.guardar()
        return boleto

    def anular(self, numero_boleto):
        for b in self.boletos:
            if b.numero == int(numero_boleto):
                if b.estado == "Anulado":
                    raise ValueError("Ese boleto ya esta anulado")
                b.estado = "Anulado"
                viaje = self.buscar_por_codigo(b.codigo_viaje)
                if viaje is not None:
                    viaje.asientos += b.cantidad
                self.guardar()
                return b
        raise ValueError("No se encontro ese numero de boleto")

    def eliminar_viaje(self, indice):
        eliminado = self.viajes.pop(indice)
        self.guardar()
        return eliminado

    def guardar(self):
        with self.archivo_viajes.open("w", encoding="utf-8") as f:
            for v in self.viajes:
                f.write(f"{v.codigo}|{v.hora_salida}|{v.precio}|{v.asientos}\n")

        with self.archivo_boletos.open("w", encoding="utf-8") as f:
            for b in self.boletos:
                f.write(f"{b.numero}|{b.codigo_viaje}|{b.cantidad}|{b.total}|{b.fecha}|{b.estado}\n")

    def cargar(self):
        self.viajes = []
        self.boletos = []

        if self.archivo_viajes.exists():
            with self.archivo_viajes.open("r", encoding="utf-8") as f:
                for linea in f:
                    if linea.strip():
                        datos = linea.strip().split("|")
                        self.viajes.append(Viaje(datos[0], datos[1], datos[2], datos[3]))

        if self.archivo_boletos.exists():
            with self.archivo_boletos.open("r", encoding="utf-8") as f:
                for linea in f:
                    if linea.strip():
                        datos = linea.strip().split("|")
                        self.boletos.append(
                            Boleto(datos[0], datos[1], datos[2], datos[3], datos[4], datos[5])
                        )