from pathlib import Path
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import *
from PyQt6.uic import loadUi

CARPETA = Path(__file__).resolve().parent


class VentanaCooperativa(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA / "ventana_coperativa.ui"), self)

        logo = QPixmap(str(CARPETA / "logo.png"))
        if not logo.isNull():
            self.label_5.setPixmap(logo.scaled(60, 60))

        self.txt_codigo.setPlaceholderText("Ingrese el codigo de viaje")
        self.txt_hora.setPlaceholderText("Ingrese la hora")
        self.txt_precio.setPlaceholderText("Ingrese el precio")
        self.txt_asientos.setPlaceholderText("Ingrese los asientos")
        self.txt_codigo_venta.setPlaceholderText("Cod. viaje")
        self.txt_cantidad.setPlaceholderText("Cantidad")

        self.cajas = {
            "codigo": self.txt_codigo,
            "hora": self.txt_hora,
            "precio": self.txt_precio,
            "asientos": self.txt_asientos,
        }

        for t in (self.tabla, self.tabla_boletos):
            t.verticalHeader().setVisible(False)
            t.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
            t.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
            t.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
            t.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

    def datos_formulario(self):
        return {
            "codigo": self.txt_codigo.text(),
            "hora_salida": self.txt_hora.text(),
            "precio": self.txt_precio.text(),
            "asientos": self.txt_asientos.text(),
        }

    def codigo_venta_texto(self):
        return self.txt_codigo_venta.text().strip()

    def cantidad_texto(self):
        return self.txt_cantidad.text().strip()

    def fila_viaje(self):
        filas = self.tabla.selectionModel().selectedRows()
        return filas[0].row() if filas else -1

    def numero_boleto_seleccionado(self):
        filas = self.tabla_boletos.selectionModel().selectedRows()
        if not filas:
            return None
        item = self.tabla_boletos.item(filas[0].row(), 0)
        return int(item.text()) if item else None

    def mostrar_viajes(self, viajes):
        self.tabla.setRowCount(0)
        for v in viajes:
            fila = self.tabla.rowCount()
            self.tabla.insertRow(fila)
            datos = [v.codigo, v.hora_salida, f"{v.precio:.2f}", str(v.asientos)]
            for col, val in enumerate(datos):
                self.tabla.setItem(fila, col, QTableWidgetItem(val))

    def mostrar_boletos(self, boletos):
        self.tabla_boletos.setRowCount(0)
        for b in boletos:
            fila = self.tabla_boletos.rowCount()
            self.tabla_boletos.insertRow(fila)
            datos = [
                str(b.numero),
                b.codigo_viaje,
                str(b.cantidad),
                f"{b.total:.2f}",
                b.fecha,
                b.estado,
            ]
            for col, val in enumerate(datos):
                self.tabla_boletos.setItem(fila, col, QTableWidgetItem(val))

    def marcar_errores(self, campos):
        for nombre, caja in self.cajas.items():
            caja.setProperty("error", nombre in campos)
            caja.style().unpolish(caja)
            caja.style().polish(caja)

    def mostrar_estado(self, mensaje, total=None):
        extra = f" · Total: {total} viajes" if total is not None else ""
        self.statusBar().showMessage(f"{mensaje}{extra}")

    def mostrar_aviso(self, titulo, mensaje):
        QMessageBox.warning(self, titulo, mensaje)

    def confirmar(self, texto):
        resp = QMessageBox.question(
            self,
            "Confirmar",
            texto,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        return resp == QMessageBox.StandardButton.Yes

    def limpiar(self):
        self.txt_codigo.clear()
        self.txt_hora.clear()
        self.txt_precio.clear()
        self.txt_asientos.clear()
        self.marcar_errores([])
        self.txt_codigo.setFocus()