# Alvarado Pablo - Ortiz Steven
# M3A
# TSUDS
from datetime import datetime


class Evento:
    def _init_(self, codigo, nombre, precio, aforo):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.aforo = aforo

    def a_linea(self):
        return f"{self.codigo},{self.nombre},{self.precio},{self.aforo}"


class Inscripcion:
    def _init_(
        self, numero, codigo_evento, cantidad, es_estudiante, total, fecha, estado
    ):
        self.numero = numero
        self.codigo_evento = codigo_evento
        self.cantidad = cantidad
        self.es_estudiante = es_estudiante
        self.total = total
        self.fecha = fecha
        self.estado = estado

    def a_linea(self):
        if self.es_estudiante:
            est = "si"
        else:
            est = "no"
        return (
            f"{self.numero},{self.codigo_evento},{self.cantidad},{est},"
            f"{self.total},{self.fecha},{self.estado}"
        )


class Eventos:
    def _init_(self):
        self.eventos = []
        self.inscripciones = []
        self.cargar()

    def validar_nombre(self, nombre):
        if nombre == "":
            raise ValueError("El nombre es obligatorio.")
        if "," in nombre:
            raise ValueError("El nombre no puede tener comas.")

    def validar_precio(self, precio):
        if precio <= 0:
            raise ValueError("El precio debe ser mayor que 0.")

    def validar_aforo(self, aforo):
        if aforo <= 0:
            raise ValueError("El aforo debe ser mayor que 0.")

    def validar_cantidad(self, codigo, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que 0.")
        libres = self.cupos_libres(codigo)
        if cantidad > libres:
            raise ValueError(f"Solo hay {libres} cupos.")

    def registrar(self, nombre, precio, aforo):
        self.validar_nombre(nombre)
        self.validar_precio(precio)
        self.validar_aforo(aforo)
        codigo = len(self.eventos) + 1
        self.eventos.append(Evento(codigo, nombre, precio, aforo))
        return codigo

    def buscar_por_codigo(self, codigo):
        for e in self.eventos:
            if e.codigo == codigo:
                return e
        raise ValueError("No existe ese código.")

    def buscar(self, texto):
        resultado = []
        for e in self.eventos:
            if texto.lower() in e.nombre.lower():
                resultado.append(e)
        return resultado