from modelo import Eventos


class ControladorEventos:
    def __init__(self, vista):
        self.modelo = Eventos()
        self.vista = vista

        self.vista.pushButton_2.clicked.connect(self.registrar)
        self.vista.pushButton.clicked.connect(self.vista.limpiar)
        self.vista.btn_buscar.clicked.connect(self.buscar)
        self.vista.btn_todos.clicked.connect(self.mostrar)
        self.vista.btn_inscribir.clicked.connect(self.inscribir)
        self.vista.btn_anular.clicked.connect(self.anular)
        self.vista.tabla_inscripciones.itemSelectionChanged.connect(self.activar_anular)

        self.mostrar()
        self.mostrar_inscripciones()
        self.mostrar_reporte()

    def filas(self, eventos):
        resultado = []
        for e in eventos:
            resultado.append((e, self.modelo.cupos_libres(e.codigo)))
        return resultado

    def mostrar(self):
        self.vista.mostrar_eventos(self.filas(self.modelo.eventos))

    def mostrar_inscripciones(self):
        self.vista.mostrar_inscripciones(self.modelo.inscripciones)

    def mostrar_reporte(self):
        self.vista.mostrar_reporte(self.modelo.reporte())

    def activar_anular(self):
        self.vista.btn_anular.setEnabled(self.vista.numero_seleccionado() != 0)

    def registrar(self):
        nombre, precio, aforo = self.vista.datos_evento()
        try:
            precio = float(precio.replace(",", "."))
            aforo = int(aforo)
        except ValueError:
            self.vista.aviso("El precio y el aforo deben ser números.")
            return
        try:
            codigo = self.modelo.registrar(nombre, precio, aforo)
        except ValueError as e:
            self.vista.aviso(str(e))
            return
        self.modelo.guardar()
        self.vista.limpiar()
        self.mostrar()
        self.mostrar_reporte()
        self.vista.mensaje(f"Evento registrado con código {codigo}.")

    def buscar(self):
        texto = self.vista.texto_busqueda()
        encontrados = self.modelo.buscar(texto)
        if encontrados:
            self.vista.mostrar_eventos(self.filas(encontrados))
        else:
            self.vista.aviso("No se encontraron eventos.")

    def inscribir(self):
        codigo = self.vista.codigo_seleccionado()
        if codigo == 0:
            self.vista.aviso("Seleccione un evento de la tabla.")
            return
        cantidad, est = self.vista.datos_inscripcion()
        try:
            numero, total, libres = self.modelo.inscribir(codigo, cantidad, est)
        except ValueError as e:
            self.vista.aviso(str(e))
            return
        self.modelo.guardar()
        self.vista.limpiar_inscripcion()
        self.mostrar()
        self.mostrar_inscripciones()
        self.mostrar_reporte()
        self.vista.mensaje(
            f"Inscripción N.º {numero} registrada. Total: ${total:.2f}. Quedan {libres} cupos."
        )

    def anular(self):
        numero = self.vista.numero_seleccionado()
        if numero == 0:
            self.vista.aviso("Seleccione una inscripción de la tabla.")
            return
        if not self.vista.confirmar(f"¿Anular la inscripción N.º {numero}?"):
            return
        try:
            i = self.modelo.anular(numero)
        except ValueError as e:
            self.vista.aviso(str(e))
            return
        self.modelo.guardar()
        self.mostrar()
        self.mostrar_inscripciones()
        self.mostrar_reporte()
        self.vista.mensaje(
            f"Inscripción anulada. Vuelven {i.cantidad} cupos al código {i.codigo_evento}."
        )
