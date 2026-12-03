from modelo import Viaje


class ControladorCooperativa:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

        if not self.modelo.viajes:
            self.modelo.viajes = [
                Viaje("1", "06:00", 9.50, 40),
                Viaje("2", "10:30", 9.50, 40),
                Viaje("3", "15:00", 10.00, 30),
            ]
            self.modelo.guardar()

        self.vista.btn_guardar.clicked.connect(self.guardar)
        self.vista.btn_limpiar.clicked.connect(self.vista.limpiar)
        self.vista.btn_vender.clicked.connect(self.vender)
        self.vista.btn_anular.clicked.connect(self.anular)
        self.vista.btn_eliminar.clicked.connect(self.eliminar)

        self.actualizar("Listo")

    def actualizar(self, mensaje):
        self.vista.mostrar_viajes(self.modelo.viajes)
        self.vista.mostrar_boletos(self.modelo.boletos)
        self.vista.mostrar_estado(mensaje, len(self.modelo.viajes))

    def guardar(self):
        datos = self.vista.datos_formulario()
        errores_formato = []

        try:
            precio = float(datos["precio"].strip())
        except ValueError:
            precio = -1.0
            errores_formato.append(("precio", "Ingrese un precio valido"))

        try:
            asientos = int(datos["asientos"].strip())
        except ValueError:
            asientos = -1
            errores_formato.append(("asientos", "Ingrese asientos enteros"))

        viaje = Viaje(datos["codigo"], datos["hora_salida"], precio, asientos)
        errores = viaje.validar()
        for err in errores_formato:
            if err[0] not in [c for c, _ in errores]:
                errores.append(err)

        self.vista.marcar_errores([campo for campo, _ in errores])
        if errores:
            self.vista.mostrar_estado(errores[0][1], len(self.modelo.viajes))
            return

        try:
            self.modelo.registrar(viaje)
        except ValueError as error:
            self.vista.mostrar_aviso("Aviso", str(error))
            return

        self.vista.limpiar()
        self.actualizar(f"Guardado: viaje {viaje.codigo}")

    def vender(self):
        codigo_viaje = self.vista.codigo_venta_texto()
        if not codigo_viaje:
            self.vista.mostrar_aviso("Aviso", "Ingrese el codigo del viaje")
            return

        cant_txt = self.vista.cantidad_texto()
        if not cant_txt.isdigit():
            self.vista.mostrar_aviso("Aviso", "Ingrese una cantidad numerica")
            return

        try:
            boleto = self.modelo.vender(codigo_viaje, int(cant_txt))
        except ValueError as error:
            self.vista.mostrar_aviso("Aviso", str(error))
            return

        self.vista.txt_codigo_venta.clear()
        self.vista.txt_cantidad.clear()
        self.actualizar(f"Boleto #{boleto.numero} vendido · Total: ${boleto.total:.2f}")

    def anular(self):
        numero = self.vista.numero_boleto_seleccionado()
        if numero is None:
            self.vista.mostrar_aviso("Aviso", "Seleccione un boleto de la tabla")
            return

        if not self.vista.confirmar(f"Anular el boleto #{numero}?"):
            return

        try:
            boleto = self.modelo.anular(numero)
        except ValueError as error:
            self.vista.mostrar_aviso("Aviso", str(error))
            return

        self.actualizar(f"Boleto #{boleto.numero} anulado")

    def eliminar(self):
        indice = self.vista.fila_viaje()
        if indice < 0:
            self.vista.mostrar_aviso("Aviso", "Seleccione un viaje de la tabla")
            return

        viaje = self.modelo.viajes[indice]
        if not self.vista.confirmar(f"Eliminar el viaje {viaje.codigo}?"):
            return

        self.modelo.eliminar_viaje(indice)
        self.actualizar(f"Eliminado: viaje {viaje.codigo}")