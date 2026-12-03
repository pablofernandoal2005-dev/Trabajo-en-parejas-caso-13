# POO II · Guía Práctica 2 · Patrón MVC con Qt Designer

**Pareja N.º 13** · **Caso 13: Eventos del instituto**

TEC Azuay · POO II · M3A

## Integrantes

| Nombre | Usuario de GitHub |
|---|---|
| Pablo Alvarado | [@pablofernandoal2005-dev](https://github.com/pablofernandoal2005-dev) |
| Steven Ortiz | [@stiiiv21](https://github.com/stiiiv21) |

## Contenido del repositorio

```text
.
├── README.md
├── registro_mvc/
│   ├── main.py
│   ├── modelo.py
│   ├── vista.py
│   ├── controlador.py
│   ├── ventana_registro.ui
│   ├── estilo.qss
│   ├── logo.png
│   └── capturas/
└── caso_13/
    ├── main.py
    ├── modelo.py
    ├── vista.py
    ├── controlador.py
    ├── ventana_eventos.ui
    ├── estilo.qss
    ├── logo.png
    ├── consola/            (versión de consola de la Guía Práctica 2)
    └── capturas/
        ├── 01_eventos_iniciales.png
        ├── 02_registrar_evento.png
        ├── 03_nombre_vacio.png
        ├── 04_inscribir.png
        ├── 05_sin_cupos.png
        ├── 06_sin_seleccion.png
        ├── 07_anular.png
        ├── 08_ya_anulada.png
        ├── 09_reporte.png
        └── 10_persistencia.png
```

## Cómo ejecutar

Requisitos: **Python 3.10 o superior** y **PyQt6**.

Instalar la dependencia:

```bash
pip install PyQt6
```

Ejecutar el caso 13:

```bash
cd caso_13
python main.py
```

Ejecutar el ejemplo Registro de Estudiantes:

```bash
cd registro_mvc
python main.py
```

Ejecute siempre desde la carpeta del proyecto. El caso 13 guarda `eventos.txt` e `inscripciones.txt` en su carpeta cada vez que se registra, inscribe o anula algo, y también al cerrar la ventana. Los vuelve a leer al abrir el programa. `registro_mvc` guarda en `registros.csv`.

## Caso 13: Eventos del instituto

Sistema para registrar eventos con aforo limitado e inscribir participantes, separado en **Modelo, Vista y Controlador**. Reutiliza el modelo de la versión de consola y le agrega una ventana hecha en Qt Designer con el `estilo.qss` de la docente.

| Capa | Archivo | Responsabilidad |
|---|---|---|
| Modelo | `modelo.py` | Clases `Evento`, `Inscripcion` y `Eventos`: datos, reglas (`ValueError`), búsqueda, reporte y archivos `.txt` |
| Vista | `vista.py` y `ventana_eventos.ui` | Ventana de Qt Designer: lee lo escrito y muestra tablas, reporte y mensajes |
| Controlador | `controlador.py` | Conecta los botones con el modelo y le dice a la vista qué mostrar |

Reglas que valida el modelo: nombre obligatorio y sin comas, precio mayor que 0, aforo mayor que 0, cantidad mayor que 0, código existente, cupos suficientes, 50 % de descuento para estudiantes TEC, y anular solo inscripciones activas (los cupos vuelven al evento).

### Opciones de la guía en la ventana

| Opción | Dónde está |
|---|---|
| 1. Registrar evento | Formulario «Registrar evento» (botón «Limpiar» borra los campos) |
| 2. Mostrar eventos | Tabla «Eventos» (botón «Ver todos») |
| 3. Inscribir | Botón «Inscribir en el evento seleccionado», con cantidad y casilla «Estudiante TEC» |
| 4. Buscar por nombre | Campo de búsqueda y botón «Buscar» |
| 5. Anular inscripción | Botón «Anular seleccionada» sobre la tabla «Inscripciones», con confirmación |
| 6. Mostrar inscripciones | Tabla «Inscripciones» |
| 7. Reporte general | Panel «Reporte general» |
| 8. Salir (guarda los archivos) | Cerrar la ventana guarda los datos |

### Pruebas del caso 13

| Prueba | Resultado esperado | Captura |
|---|---|---|
| Al abrir | Se ven los 3 eventos iniciales (Taller de Python, Congreso de Big Data, Hackathon) | ![Inicio](caso_13/capturas/01_eventos_iniciales.png) |
| Registrar un evento nuevo | Recibe el código 4 | ![Registro de evento](caso_13/capturas/02_registrar_evento.png) |
| Registrar con el nombre vacío | Sale un error | ![Nombre vacío](caso_13/capturas/03_nombre_vacio.png) |
| Inscribir: evento 1, cantidad 2, estudiante TEC | Inscripción N.º 1 registrada. Total: $10.00. Quedan 28 cupos | ![Inscripción](caso_13/capturas/04_inscribir.png) |
| Inscribir: evento 2, cantidad 101 | Error: solo hay 100 cupos | ![Sin cupos](caso_13/capturas/05_sin_cupos.png) |
| Inscribir sin elegir un evento | Aviso: seleccione un evento de la tabla | ![Sin selección](caso_13/capturas/06_sin_seleccion.png) |
| Anular la inscripción 1 | Se pide confirmación y vuelven 2 cupos al evento 1 | ![Anular](caso_13/capturas/07_anular.png) |
| Anular la inscripción 1 otra vez | Error: la inscripción ya está anulada | ![Ya anulada](caso_13/capturas/08_ya_anulada.png) |
| Reporte general | Eventos, cupos libres, activas, anuladas, total recaudado y eventos llenos | ![Reporte](caso_13/capturas/09_reporte.png) |
| Cerrar y volver a ejecutar | Los datos se conservan | ![Persistencia](caso_13/capturas/10_persistencia.png) |

## Ejemplo: Registro de Estudiantes

Réplica del ejemplo de las diapositivas, con los `objectName` indicados y el `estilo.qss` de la docente. Pruebas de la diapositiva 18:

| Prueba | Captura |
|---|---|
| 1. _(escribir la prueba)_ | ![Prueba 1](registro_mvc/capturas/prueba1.png) |
| 2. _(escribir la prueba)_ | ![Prueba 2](registro_mvc/capturas/prueba2.png) |
| 3. _(escribir la prueba)_ | ![Prueba 3](registro_mvc/capturas/prueba3.png) |
| 4. _(escribir la prueba)_ | ![Prueba 4](registro_mvc/capturas/prueba4.png) |
| 5. _(escribir la prueba)_ | ![Prueba 5](registro_mvc/capturas/prueba5.png) |

## Qué hizo cada integrante

### Pablo Alvarado

- Mitad del modelo y mitad del controlador.
- Diseño de la ventana en Qt Designer y estilos, junto con Steven.
- Subida de imágenes al repositorio.

### Steven Ortiz

- Mitad del modelo y mitad del controlador.
- Diseño de la ventana en Qt Designer y estilos, junto con Pablo.
- Subida de imágenes al repositorio.
- La mayoría de las capturas de las pruebas.

El detalle de los cambios de cada uno está en el historial de commits del repositorio.
