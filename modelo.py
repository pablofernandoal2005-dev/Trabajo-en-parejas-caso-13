# Alvarado Pablo - Ortiz Steven
# M3A
# TSUDS
import os
from datetime import datetime


class Evento:
    def __init__(self, codigo, nombre, precio, aforo):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.aforo = aforo

    def a_linea(self):
        return f"{self.codigo},{self.nombre},{self.precio},{self.aforo}"


class Inscripcion:
    def __init__(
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


class eventos:
    ARCH_EVENTOS = "eventos.txt"
    ARCH_INSCRIPCIONES = "inscripciones.txt"

    def __init__(self):
        self.eventos = []
        self.inscripciones = []
        self.cargar()

    def registrar(self, nombre, precio, aforo):
        nombre = nombre.strip()
        if nombre == "":
            raise ValueError("El nombre es obligatorio.")
        if "," in nombre:
            raise ValueError("El nombre no puede tener comas.")
        if precio <= 0:
            raise ValueError("El precio debe ser mayor que 0.")
        if aforo <= 0:
            raise ValueError("El aforo debe ser mayor que 0.")
        codigo = max([e.codigo for e in self.eventos], default=0) + 1
        self.eventos.append(Evento(codigo, nombre, precio, aforo))
        return codigo

    def buscar_por_codigo(self, codigo):
        for e in self.eventos:
            if e.codigo == codigo:
                return e
            raise ValueError("no existe ese codigo")

    def buscar(self, texto):
        texto = texto.srip().lower()
        return [e for e in self.eventos if texto in e.nombre.lower()]

    def cupos_libres(self, codigo):
        evento = sef.buscar_por_codigo(codigo)
        usados = sum(
            i.cantidad
            for i in self.inscripciones
            if i.codigo_evento == codigo and i.estado == "activa"
        )
        return eventos.aforo - usados
