import os
import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication
from vista import VentanaEventos
from controlador import ControladorEventos

CARPETA = Path(__file__).parent
os.chdir(CARPETA)

app = QApplication(sys.argv)
app.setStyle("Fusion")
estilos = CARPETA / "estilo.qss"
if estilos.exists():
    app.setStyleSheet(estilos.read_text(encoding="utf-8"))

vista = VentanaEventos()
controlador = ControladorEventos(vista)
app.aboutToQuit.connect(controlador.modelo.guardar)

vista.show()
sys.exit(app.exec())
