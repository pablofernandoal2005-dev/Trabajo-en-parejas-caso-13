# Alvarado Pablo - Ortiz Steven
# M3A
# TSUDS


class VistaEventos:
    def menu(self):
        print("\n------- Eventos del instituto ------")
        print("1. Registrar evento")
        print("2. Mostrar eventos")
        print("3. Inscribir")
        print("4. Buscar por nombre")
        print("5. Anular inscripción")
        print("6. Mostrar inscripciones")
        print("7. Reporte general")
        print("8. Salir")

    def pedir_texto(self, mensaje):
        return input(mensaje).strip()

    def pedir_entero(self, mensaje):
        try:
            return int(input(mensaje))
        except ValueError:
            raise ValueError("Debe ser un número entero.")

    def pedir_decimal(self, mensaje):
        try:
            return float(input(mensaje).replace(",", "."))
        except ValueError:
            raise ValueError("Debe ser un número decimal.")

    def pedir_si_o_no(self, mensaje):
        return input(mensaje + " (s/n): ").strip().lower() in ("s", "si", "sí")

    def mostrar_eventos(self, filas):
        # filas: lista de (evento, cupos libres)
        print("\nCód | Nombre | Precio | Aforo | Libres")
        for e, libres in filas:
            print(f"{e.codigo} | {e.nombre} | ${e.precio:.2f} | {e.aforo} | {libres}")

    def mostrar_inscripciones(self, inscripciones):
        print("\nN.º | Evento | Cant | TEC | Total | Fecha | Estado")
        for i in inscripciones:
            if i.es_estudiante:
                est = "sí"
            else:
                est = "no"
            print(
                f"{i.numero} | {i.codigo_evento} | {i.cantidad} | {est} | "
                f"${i.total:.2f} | {i.fecha} | {i.estado}"
            )

    def mostrar_reporte(self, r):
        print("\n===== REPORTE GENERAL =====")
        print("Eventos:", r["eventos"])
        print("Cupos libres:", r["cupos_libres"])
        print("Inscripciones activas:", r["activas"])
        print("Inscripciones anuladas:", r["anuladas"])
        print(f"Total recaudado: ${r['recaudado']:.2f}")
        if r["llenos"]:
            print("Eventos llenos:", ", ".join(r["llenos"]))
        else:
            print("Eventos llenos: ninguno")

    def mensajes(self, texto):
        print(texto)

    def error(self, texto):
        print("Error:", texto)


# Reto Parte 5: hereda todo de VistaEventos y solo cambia 2 métodos
class VistaCompacta(VistaEventos):
    def mostrar_eventos(self, filas):
        print()
        for e, libres in filas:
            if libres > 0:
                marca = "🟢"
            else:
                marca = "🔴"
            print(marca, e.codigo, e.nombre, f"(libres: {libres})")

    def mostrar_inscripciones(self, inscripciones):
        print()
        for i in inscripciones:
            print(
                f"#{i.numero} evento {i.codigo_evento} x{i.cantidad} "
                f"${i.total:.2f} [{i.estado}]"
            )
