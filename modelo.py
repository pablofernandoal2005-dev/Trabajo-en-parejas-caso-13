# Alvarado Pablo - Ortiz Steven
# M3A
# TSUDS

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


class Eventos:
    def __init__(self):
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

    def cupos_libres(self, codigo):
        evento = self.buscar_por_codigo(codigo)
        usados = 0
        for i in self.inscripciones:
            if i.codigo_evento == codigo and i.estado == "activa":
                usados += i.cantidad
        return evento.aforo - usados

    def inscribir(self, codigo, cantidad, es_estudiante):
        evento = self.buscar_por_codigo(codigo)
        self.validar_cantidad(codigo, cantidad)
        total = evento.precio * cantidad
        if es_estudiante:
            total = total * 0.5
        numero = len(self.inscripciones) + 1
        fecha = datetime.now().strftime("%Y-%m-%d")
        self.inscripciones.append(
            Inscripcion(numero, codigo, cantidad, es_estudiante, total, fecha, "activa")
        )
        return numero, total, self.cupos_libres(codigo)

    def buscar_inscripcion(self, numero):
        for i in self.inscripciones:
            if i.numero == numero:
                return i
        raise ValueError("No existe esa inscripción.")

    def anular(self, numero):
        for i in self.inscripciones:
            if i.numero == numero:
                if i.estado == "anulada":
                    raise ValueError("La inscripción ya está anulada.")
                i.estado = "anulada"
                return i
        raise ValueError("No existe esa inscripción.")

    def reporte(self):
        activas = 0
        anuladas = 0
        recaudado = 0
        for i in self.inscripciones:
            if i.estado == "activa":
                activas += 1
                recaudado += i.total
            else:
                anuladas += 1
        libres = 0
        llenos = []
        for e in self.eventos:
            c = self.cupos_libres(e.codigo)
            libres += c
            if c == 0:
                llenos.append(e.nombre)
        return {
            "eventos": len(self.eventos),
            "cupos_libres": libres,
            "activas": activas,
            "anuladas": anuladas,
            "recaudado": recaudado,
            "llenos": llenos,
        }

    def guardar(self):
        with open("eventos.txt", "w", encoding="utf-8") as f:
            for e in self.eventos:
                f.write(e.a_linea() + "\n")
        with open("inscripciones.txt", "w", encoding="utf-8") as f:
            for i in self.inscripciones:
                f.write(i.a_linea() + "\n")

    def cargar(self):
        try:
            with open("eventos.txt", "r", encoding="utf-8") as f:
                for linea in f:
                    if linea.strip() != "":
                        c, n, p, a = linea.strip().split(",")
                        self.eventos.append(Evento(int(c), n, float(p), int(a)))
        except FileNotFoundError:
            self.eventos = [
                Evento(1, "Taller de Python", 10.00, 30),
                Evento(2, "Congreso de Big Data", 25.00, 100),
                Evento(3, "Hackathon", 5.00, 40),
            ]
        try:
            with open("inscripciones.txt", "r", encoding="utf-8") as f:
                for linea in f:
                    if linea.strip() != "":
                        n, c, q, est, t, fe, es = linea.strip().split(",")
                        self.inscripciones.append(
                            Inscripcion(
                                int(n), int(c), int(q), est == "si", float(t), fe, es
                            )
                        )
        except FileNotFoundError:
            pass
