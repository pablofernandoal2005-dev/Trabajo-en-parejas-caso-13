# Alvarado Pablo - Ortiz Steven
# M3A
# TSUDS
from modelo import Eventos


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

    # ---------- pedir datos hasta que sean válidos ----------
    def pedir_nombre(self):
        while True:
            try:
                nombre = self.vista.pedir_texto("Nombre: ")
                self.modelo.validar_nombre(nombre)
                return nombre
            except ValueError as e:
                self.vista.error(e)

    def pedir_precio(self):
        while True:
            try:
                precio = self.vista.pedir_decimal("Precio: ")
                self.modelo.validar_precio(precio)
                return precio
            except ValueError as e:
                self.vista.error(e)

    def pedir_aforo(self):
        while True:
            try:
                aforo = self.vista.pedir_entero("Aforo: ")
                self.modelo.validar_aforo(aforo)
                return aforo
            except ValueError as e:
                self.vista.error(e)

    def pedir_codigo(self):
        # devuelve el código válido, o 0 si el usuario cancela
        while True:
            try:
                codigo = self.vista.pedir_entero(
                    "Código del evento (0 para cancelar): "
                )
                if codigo == 0:
                    return 0
                self.modelo.buscar_por_codigo(codigo)
                return codigo
            except ValueError as e:
                self.vista.error(e)

    def pedir_cantidad(self, codigo):
        while True:
            try:
                cantidad = self.vista.pedir_entero("Cantidad: ")
                self.modelo.validar_cantidad(codigo, cantidad)
                return cantidad
            except ValueError as e:
                self.vista.error(e)

    def pedir_numero_inscripcion(self):
        # devuelve el número válido, o 0 si el usuario cancela
        while True:
            try:
                numero = self.vista.pedir_entero(
                    "N.º de inscripción (0 para cancelar): "
                )
                if numero == 0:
                    return 0
                self.modelo.buscar_inscripcion(numero)
                return numero
            except ValueError as e:
                self.vista.error(e)

    # ---------- opciones del menú ----------
    def filas(self, eventos):
        resultado = []
        for e in eventos:
            resultado.append((e, self.modelo.cupos_libres(e.codigo)))
        return resultado

    def registrar(self):
        nombre = self.pedir_nombre()
        precio = self.pedir_precio()
        aforo = self.pedir_aforo()
        codigo = self.modelo.registrar(nombre, precio, aforo)
        self.vista.mensajes(f"Evento registrado con código {codigo}.")

    def mostrar(self):
        self.vista.mostrar_eventos(self.filas(self.modelo.eventos))

    def inscribir(self):
        codigo = self.pedir_codigo()
        if codigo == 0:
            self.vista.mensajes("Inscripción cancelada.")
            return
        cantidad = self.pedir_cantidad(codigo)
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
        numero = self.pedir_numero_inscripcion()
        if numero == 0:
            self.vista.mensajes("Anulación cancelada.")
            return
        i = self.modelo.anular(numero)
        self.vista.mensajes(
            f"Inscripción anulada. Vuelven {i.cantidad} cupos "
            f"al código {i.codigo_evento}."
        )
