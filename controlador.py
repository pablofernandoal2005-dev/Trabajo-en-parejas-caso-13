# Alvarado Pablo - Ortiz Steven
# M3A
# TSUDS
from modelo import Eventos
from Vista import VistaEventos, VistaCompacta


class ControladorEventos:
    def __init__(self, vista):
        self.modelo = Eventos()
        self.vista = vista

    def ejecutar(self):
        while True:
            self.vista.menu()
            try:
                opcion = self.vista.pedir_entero("Elija una opción: ")
                if opcion == 1:
                    self.registrar()
                elif opcion == 2:
                    self.mostrar()
                elif opcion == 3:
                    self.inscribir()
                elif opcion == 4:
                    self.buscar()
                elif opcion == 5:
                    self.anular()
                elif opcion == 6:
                    self.vista.mostrar_inscripciones(self.modelo.inscripciones)
                elif opcion == 7:
                    self.vista.mostrar_reporte(self.modelo.reporte())
                elif opcion == 8:
                    self.modelo.guardar()
                    self.vista.mensajes("Datos guardados. Hasta luego.")
                    break
                else:
                    self.vista.mensajes("Opción no válida (1 a 8).")
            except ValueError as e:
                self.vista.error(e)

    def filas(self, eventos):
        resultado = []
        for e in eventos:
            resultado.append((e, self.modelo.cupos_libres(e.codigo)))
        return resultado

    def registrar(self):
        nombre = self.vista.pedir_texto("Nombre: ")
        precio = self.vista.pedir_decimal("Precio: ")
        aforo = self.vista.pedir_entero("Aforo: ")
        codigo = self.modelo.registrar(nombre, precio, aforo)
        self.vista.mensajes(f"Evento registrado con código {codigo}.")

    def mostrar(self):
        self.vista.mostrar_eventos(self.filas(self.modelo.eventos))

    def inscribir(self):
        codigo = self.vista.pedir_entero("Código del evento: ")
        cantidad = self.vista.pedir_entero("Cantidad: ")
        est = self.vista.pedir_si_o_no("¿Es estudiante TEC?")
        numero, total, libres = self.modelo.inscribir(codigo, cantidad, est)
        self.vista.mensajes(
            f"Inscripción N.º {numero} registrada. "
            f"Total: ${total:.2f}. Quedan {libres} cupos."
        )

    def buscar(self):
        texto = self.vista.pedir_texto("Nombre a buscar: ")
        encontrados = self.modelo.buscar(texto)
        if encontrados:
            self.vista.mostrar_eventos(self.filas(encontrados))
        else:
            self.vista.mensajes("No se encontraron eventos.")

    def anular(self):
        numero = self.vista.pedir_entero("N.º de inscripción: ")
        i = self.modelo.anular(numero)
        self.vista.mensajes(
            f"Inscripción anulada. Vuelven {i.cantidad} cupos "
            f"al código {i.codigo_evento}."
        )


if __name__ == "__main__":
    ControladorEventos(VistaEventos()).ejecutar()
