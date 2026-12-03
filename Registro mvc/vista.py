from pathlib import Path
from PyQt6.QtCore import QRegularExpression, Qt
from PyQt6.QtGui import QPixmap, QRegularExpressionValidator
from PyQt6.QtWidgets import (
    QAbstractItemView,
    QHeaderView,
    QMainWindow,
    QMessageBox,
    QTableWidgetItem,
)
from PyQt6.uic import loadUi
from modelo import ESTADOS_CIVILES

CARPETA = Path(__file__).parent


class VentanaRegistro(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA / "ventana_registro.ui"), self)

        logo = CARPETA / "logo.png"
        if logo.exists():
            pix = QPixmap(str(logo))
            self.label_5.setPixmap(
                pix.scaled(
                    230,
                    70,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )

        self.txt_nombre.setPlaceholderText("Ej.: María José")
        self.txt_apellido.setPlaceholderText("Ej.: Pérez Ordóñez")
        self.txt_cedula.setPlaceholderText("10 dígitos")
        self.txt_celular.setPlaceholderText("Ej.: 0991234567")
        self.txt_direccion.setPlaceholderText(
            "Ej.: Av. Huayna Cápac y Calle Larga, Cuenca"
        )
        self.txt_cedula.setValidator(
            QRegularExpressionValidator(QRegularExpression(r"\d{0,10}"))
        )
        self.txt_celular.setValidator(
            QRegularExpressionValidator(QRegularExpression(r"\d{0,10}"))
        )

        self.cmb_estado_civil.addItem("Seleccione…")
        self.cmb_estado_civil.addItems(ESTADOS_CIVILES)

        self.btn_eliminar.setEnabled(False)
        self.tabla.verticalHeader().setVisible(False)
        self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabla.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tabla.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.tabla.itemSelectionChanged.connect(self.activar_eliminar)

        self.cajas = {
            "nombre": self.txt_nombre,
            "apellido": self.txt_apellido,
            "cedula": self.txt_cedula,
            "celular": self.txt_celular,
            "direccion": self.txt_direccion,
            "estado_civil": self.cmb_estado_civil,
            "genero": self.grupo_genero,
            "terminos": self.chk_terminos,
        }

    def activar_eliminar(self):
        self.btn_eliminar.setEnabled(self.fila_seleccionada() >= 0)

    def datos_formulario(self):
        genero = ""
        if self.rb_masculino.isChecked():
            genero = "Masculino"
        elif self.rb_femenino.isChecked():
            genero = "Femenino"
        estado = ""
        if self.cmb_estado_civil.currentIndex() > 0:
            estado = self.cmb_estado_civil.currentText()
        return {
            "nombre": self.txt_nombre.text(),
            "apellido": self.txt_apellido.text(),
            "cedula": self.txt_cedula.text(),
            "celular": self.txt_celular.text(),
            "direccion": self.txt_direccion.text(),
            "estado_civil": estado,
            "genero": genero,
            "acepta_terminos": self.chk_terminos.isChecked(),
        }

    def mostrar_estudiantes(self, estudiantes):
        self.tabla.setRowCount(0)
        for e in estudiantes:
            fila = self.tabla.rowCount()
            self.tabla.insertRow(fila)
            for col, valor in enumerate(e.como_lista()):
                self.tabla.setItem(fila, col, QTableWidgetItem(valor))
        self.btn_eliminar.setEnabled(False)

    def marcar_errores(self, campos):
        for nombre, caja in self.cajas.items():
            caja.setProperty("error", nombre in campos)
            caja.style().unpolish(caja)
            caja.style().polish(caja)

    def limpiar(self):
        self.txt_nombre.clear()
        self.txt_apellido.clear()
        self.txt_cedula.clear()
        self.txt_celular.clear()
        self.txt_direccion.clear()
        self.cmb_estado_civil.setCurrentIndex(0)
        self.rb_masculino.setAutoExclusive(False)
        self.rb_femenino.setAutoExclusive(False)
        self.rb_masculino.setChecked(False)
        self.rb_femenino.setChecked(False)
        self.rb_masculino.setAutoExclusive(True)
        self.rb_femenino.setAutoExclusive(True)
        self.chk_terminos.setChecked(False)
        self.marcar_errores([])

    def fila_seleccionada(self):
        return self.tabla.currentRow()

    def mostrar_estado(self, texto, error=False):
        self.statusbar.showMessage(texto)

    def mostrar_aviso(self, titulo, texto):
        QMessageBox.warning(self, titulo, texto)

    def confirmar(self, texto):
        r = QMessageBox.question(
            self,
            "Confirmar",
            texto,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        return r == QMessageBox.StandardButton.Yes
