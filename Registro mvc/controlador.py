from modelo import Estudiante


class ControladorRegistro:
    def __init__(self, vista, registro):
        self.vista = vista
        self.registro = registro

        self.vista.pushButton_2.clicked.connect(self.guardar)
        self.vista.pushButton.clicked.connect(self.vista.limpiar)
        self.vista.btn_eliminar.clicked.connect(self.eliminar)

        self.vista.mostrar_estudiantes(self.registro.estudiantes)
        self.vista.mostrar_estado(f"Total: {len(self.registro.estudiantes)} registros")
