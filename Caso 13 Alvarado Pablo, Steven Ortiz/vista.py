#STEVEN ORTIZ - PABLO ALVARADO

from pathlib import Path
from PyQt6.QtWidgets import QHeaderView, QMainWindow, QMessageBox, QTableWidgetItem
from PyQt6.uic import loadUi

CARPETA = Path(__file__).parent


class VentanaEventos(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA / "ventana_eventos.ui"), self)
        self.tabla.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.tabla_inscripciones.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

    def datos_evento(self):
        return (
            self.txt_nombre.text().strip(),
            self.txt_precio.text().strip(),
            self.txt_aforo.text().strip(),
        )

    def limpiar(self):
        self.txt_nombre.clear()
        self.txt_precio.clear()
        self.txt_aforo.clear()

    def texto_busqueda(self):
        return self.txt_buscar.text().strip()

    def datos_inscripcion(self):
        return self.spn_cantidad.value(), self.chk_estudiante.isChecked()

    def limpiar_inscripcion(self):
        self.spn_cantidad.setValue(1)
        self.chk_estudiante.setChecked(False)

    def codigo_seleccionado(self):
        fila = self.tabla.currentRow()
        if fila < 0:
            return 0
        return int(self.tabla.item(fila, 0).text())

    def numero_seleccionado(self):
        fila = self.tabla_inscripciones.currentRow()
        if fila < 0:
            return 0
        return int(self.tabla_inscripciones.item(fila, 0).text())

    def mostrar_eventos(self, filas):
        self.tabla.setRowCount(0)
        for e, libres in filas:
            fila = self.tabla.rowCount()
            self.tabla.insertRow(fila)
            self.tabla.setItem(fila, 0, QTableWidgetItem(str(e.codigo)))
            self.tabla.setItem(fila, 1, QTableWidgetItem(e.nombre))
            self.tabla.setItem(fila, 2, QTableWidgetItem(f"${e.precio:.2f}"))
            self.tabla.setItem(fila, 3, QTableWidgetItem(str(e.aforo)))
            self.tabla.setItem(fila, 4, QTableWidgetItem(str(libres)))

    def mostrar_inscripciones(self, inscripciones):
        self.tabla_inscripciones.setRowCount(0)
        for i in inscripciones:
            fila = self.tabla_inscripciones.rowCount()
            self.tabla_inscripciones.insertRow(fila)
            if i.es_estudiante:
                est = "Sí"
            else:
                est = "No"
            valores = [
                i.numero,
                i.codigo_evento,
                i.cantidad,
                est,
                f"${i.total:.2f}",
                i.fecha,
                i.estado,
            ]
            for col, valor in enumerate(valores):
                self.tabla_inscripciones.setItem(
                    fila, col, QTableWidgetItem(str(valor))
                )
        self.btn_anular.setEnabled(False)

    def mostrar_reporte(self, r):
        if r["llenos"]:
            llenos = ", ".join(r["llenos"])
        else:
            llenos = "ninguno"
        self.lbl_reporte.setText(
            f"Eventos: {r['eventos']}\n"
            f"Cupos libres: {r['cupos_libres']}\n"
            f"Inscripciones activas: {r['activas']}\n"
            f"Inscripciones anuladas: {r['anuladas']}\n"
            f"Total recaudado: ${r['recaudado']:.2f}\n"
            f"Eventos llenos: {llenos}"
        )

    def mensaje(self, texto):
        self.statusbar.showMessage(texto, 8000)

    def aviso(self, texto):
        QMessageBox.warning(self, "Advertencia", texto)

    def confirmar(self, texto):
        r = QMessageBox.question(
            self,
            "Confirmar",
            texto,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        return r == QMessageBox.StandardButton.Yes
