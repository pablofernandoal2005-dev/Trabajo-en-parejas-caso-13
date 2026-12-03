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
├── Caso 13 Alvarado Pablo, Steven Ortiz/
│   ├── README .md
│   ├── main.py
│   ├── modelo.py
│   ├── vista.py
│   ├── controlador.py
│   ├── ventana_eventos.ui
│   ├── estilo.qss
│   ├── logo.png
│   ├── eventos.txt
│   ├── inscripciones.txt
│   └── Capturas/
└── Registro mvc/
    ├── main.py
    ├── modelo.py
    ├── vista.py
    ├── controlador.py
    ├── ventana_registro.ui
    ├── estilo.qss
    ├── logo.png
    └── Capturas/
```

## Cómo ejecutar

Requisitos: **Python 3.10 o superior** y **PyQt6**.

Instalar la dependencia:

```bash
pip install PyQt6
```

Ejecutar el caso 13:

```bash
cd "Caso 13 Alvarado Pablo, Steven Ortiz"
python main.py
```

Ejecutar el ejemplo Registro de Estudiantes:

```bash
cd "Registro mvc"
python main.py
```

Conviene ejecutar desde la carpeta del proyecto. El caso 13 guarda `eventos.txt` e `inscripciones.txt` cada vez que se registra, inscribe o anula algo, y también al cerrar la ventana. Los vuelve a leer al abrir el programa. Si `eventos.txt` no existe, arranca con tres eventos de ejemplo. `Registro mvc` guarda en `registros.csv`, que se crea la primera vez que se registra un estudiante.

## Caso 13: Eventos del instituto

Programa para registrar eventos con aforo limitado e inscribir participantes, separado en **Modelo, Vista y Controlador**. Parte del modelo de la versión de consola y le agrega una ventana hecha en Qt Designer con el `estilo.qss` de la docente.

| Capa | Archivo | Responsabilidad |
|---|---|---|
| Modelo | `modelo.py` | Clases `Evento`, `Inscripcion` y `Eventos`: datos, reglas (`ValueError`), búsqueda, reporte y archivos `.txt` |
| Vista | `vista.py` y `ventana_eventos.ui` | Ventana de Qt Designer: lee lo escrito y muestra tablas, reporte y mensajes |
| Controlador | `controlador.py` | Conecta los botones con el modelo y le dice a la vista qué mostrar |
| Arranque | `main.py` | Carga el `estilo.qss`, crea la vista y el controlador y guarda los datos al cerrar |

La vista no conoce al modelo y el modelo no sabe que existe una ventana. Solo el controlador usa a los dos. Cuando el modelo rechaza un dato lanza un `ValueError`, el controlador lo atrapa y se lo pasa a la vista para que lo muestre como advertencia.

### Reglas que valida el modelo

- El nombre es obligatorio y no puede tener comas (se guarda en un archivo separado por comas).
- El precio y el aforo deben ser mayores que 0.
- La cantidad de una inscripción debe ser mayor que 0 y no puede pasar de los cupos libres.
- El código del evento tiene que existir.
- Los estudiantes TEC pagan el 50 % del total.
- Solo se puede anular una inscripción que esté activa. Al anularla, los cupos vuelven al evento.

Los cupos libres no se guardan en ningún lado. Se calculan cada vez: aforo del evento menos la suma de las cantidades de sus inscripciones activas. Por eso al anular basta con cambiar el estado a `anulada`.

### Opciones de la guía en la ventana

| Opción | Dónde está |
|---|---|
| 1. Registrar evento | Formulario de arriba (el botón «Limpiar» borra los campos) |
| 2. Mostrar eventos | Pestaña «Eventos» (botón «Ver todos») |
| 3. Inscribir | Botón «Inscribir en el evento seleccionado», con la cantidad y la casilla «Estudiante TEC» |
| 4. Buscar por nombre | Campo de búsqueda y botón «Buscar» |
| 5. Anular inscripción | Botón «Anular seleccionada» en la pestaña «Inscripciones», con confirmación |
| 6. Mostrar inscripciones | Pestaña «Inscripciones» |
| 7. Reporte general | Pestaña «Reporte general» |
| 8. Salir (guarda los archivos) | Cerrar la ventana |

### Nombres de los objetos del `.ui`

Estos son los `objectName` que usan `vista.py` y `controlador.py`:

| Objeto | Tipo | Para qué sirve |
|---|---|---|
| `txt_nombre`, `txt_precio`, `txt_aforo` | `QLineEdit` | Datos del evento nuevo |
| `pushButton_2` | `QPushButton` | Registrar evento |
| `pushButton` | `QPushButton` | Limpiar el formulario |
| `txt_buscar` | `QLineEdit` | Texto a buscar |
| `btn_buscar`, `btn_todos` | `QPushButton` | Buscar y volver a mostrar todos |
| `tabla` | `QTableWidget` | Lista de eventos |
| `spn_cantidad` | `QSpinBox` | Cantidad de entradas |
| `chk_estudiante` | `QCheckBox` | Descuento de estudiante TEC |
| `btn_inscribir` | `QPushButton` | Inscribir en el evento seleccionado |
| `tabla_inscripciones` | `QTableWidget` | Lista de inscripciones |
| `btn_anular` | `QPushButton` | Anular la inscripción seleccionada (empieza desactivado) |
| `lbl_reporte` | `QLabel` | Texto del reporte general |
| `statusbar` | `QStatusBar` | Mensajes de confirmación |

### Archivos de datos

`eventos.txt` guarda una línea por evento:

```text
codigo,nombre,precio,aforo
4,Puente Resistente,10.0,15
```

`inscripciones.txt` guarda una línea por inscripción:

```text
numero,codigo_evento,cantidad,estudiante(si/no),total,fecha,estado
2,2,12,no,300.0,2026-12-03,activa
```

Los dos son texto plano y se pueden abrir con el Bloc de notas. Los números de evento y de inscripción salen de contar cuántos hay, así que nunca se borra nada: lo anulado queda guardado con estado `anulada`.

### Pruebas del caso 13

| Prueba | Resultado esperado | Captura |
|---|---|---|
| Al abrir por primera vez | Se ven los 3 eventos iniciales (Taller de Python, Congreso de Big Data, Hackathon) con todos sus cupos libres | ![Inicio](<Capturas/Captura de pantalla 2026-12-03 103135.png>) |
| Registrar un evento nuevo: Puente Resistente, $10, aforo 15 | Recibe el código 4 y aparece en la tabla. La barra de estado dice «Evento registrado con código 4.» | ![Registro de evento](<Capturas/Captura de pantalla (357).png>) |
| Registrar con el nombre vacío (precio 20, aforo 50) | Sale una advertencia y no se crea el evento | ![Nombre vacío](<Capturas/Captura de pantalla (358).png>) |
| Inscribir: evento 1 con cantidad 1, y evento 2 con cantidad 12 | Quedan la inscripción 1 por $10.00 y la 2 por $300.00, las dos activas | ![Inscripciones](<Capturas/Captura de pantalla (360).png>) |
| Inscribir en el evento 2 más personas de las que quedan (cantidad 101) | Advertencia: solo hay 88 cupos. No se guarda nada | ![Sin cupos](<Capturas/Captura de pantalla (361).png>) |
| Inscribir sin elegir un evento de la tabla | Advertencia: seleccione un evento de la tabla | ![Sin selección](<Capturas/Captura de pantalla (362).png>) |
| Anular la inscripción 1 | Pide confirmación (Yes / No). Al aceptar, el cupo vuelve al evento 1 | ![Anular](<Capturas/Captura de pantalla (363).png>) |
| Anular la inscripción 1 otra vez | Advertencia: la inscripción ya está anulada | ![Ya anulada](<Capturas/Captura de pantalla (364).png>) |
| Reporte general | 4 eventos, 173 cupos libres, 1 inscripción activa, 1 anulada, $300.00 recaudados y ningún evento lleno | ![Reporte](<Capturas/Captura de pantalla (365).png>) |
| Cerrar y volver a ejecutar | Los datos se conservan: siguen los 4 eventos y las inscripciones | ![Persistencia](<Capturas/Captura de pantalla (369).png>) |

## Ejemplo: Registro de Estudiantes

Réplica del ejemplo de las diapositivas, con los `objectName` indicados y el `estilo.qss` de la docente. Es un formulario con nombres, apellidos, cédula, celular, dirección, estado civil, género y la casilla de términos y condiciones. Cada estudiante se agrega a una tabla y se guarda en `registros.csv`.

La validación está en `Estudiante.validar()` del modelo, que devuelve la lista de errores. El controlador marca en rojo los campos con error (propiedad `error` del `estilo.qss`) y muestra el primer mensaje en la barra de estado. La vista solo deja escribir dígitos en cédula y celular, hasta 10. El botón «Eliminar» está desactivado hasta que se selecciona una fila y pide confirmación antes de borrar.

Pruebas de la diapositiva 18:

| Prueba | Captura |
|---|---|
| 1. Pulsar «Guardar» con el formulario vacío. Los campos obligatorios se marcan en rojo y la barra de estado muestra «Ingrese los nombres». No se agrega ninguna fila | ![Prueba 1](<../Registro mvc/Capturas/prueba1.png>) |
| 2. Escribir una cédula de menos de 10 dígitos (por ejemplo 010203). El campo se marca y aparece «La cédula debe tener 10 dígitos» | ![Prueba 2](<../Registro mvc/Capturas/prueba2.png>) |
| 3. Escribir un celular que no empiece con 09 (por ejemplo 0791234567). Aparece «El celular debe tener 10 dígitos y empezar con 09» | ![Prueba 3](<../Registro mvc/Capturas/prueba3.png>) |
| 4. Llenar todos los campos bien, elegir estado civil y género, aceptar los términos y guardar. El estudiante aparece en la tabla, el formulario se limpia y la barra de estado muestra «Guardado: nombre apellido · Total: 1 registros». Al cerrar y abrir de nuevo, sigue en la tabla | ![Prueba 4](<../Registro mvc/Capturas/prueba4.png>) |
| 5. Intentar guardar otro estudiante con la misma cédula. Sale la advertencia «Cédula repetida: Ya existe un registro con la cédula ...» y no se agrega | ![Prueba 5](<../Registro mvc/Capturas/prueba5.png>) |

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
