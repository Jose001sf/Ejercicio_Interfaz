import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication

from controlador import ControladorCooperativa
from modelo import Cooperativa
from vista import VentanaCooperativa

CARPETA = Path(__file__).resolve().parent


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    ruta_qss = CARPETA / "estilo.qss"
    if ruta_qss.exists():
        app.setStyleSheet(ruta_qss.read_text(encoding="utf-8"))

    modelo = Cooperativa()
    vista = VentanaCooperativa()
    controlador = ControladorCooperativa(modelo, vista)

    vista.show()
    sys.exit(app.exec())

main()