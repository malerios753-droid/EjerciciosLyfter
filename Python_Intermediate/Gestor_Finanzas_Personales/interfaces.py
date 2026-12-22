from datetime import datetime
import FreeSimpleGUI as sg
from persistencia import exportar_a_csv


BG_MAIN = "#1E1B2E"
BG_CARD = "#2A2541"
TEXT_MAIN = "#EAE6F8"
TEXT_MUTED = "#B8B0D4"
ACCENT_CAT = "#9B72CF"      
ACCENT_INCOME = "#4ECCA3"   
ACCENT_EXPENSE = "#FF6B8B"  
ACCENT_CSV = "#56CFE1"      
ACCENT_FILTER = "#6C63FF"   

THEME_SOFT_CYBER = {
    "BACKGROUND": BG_MAIN,
    "TEXT": TEXT_MAIN,
    "INPUT": BG_CARD,
    "TEXT_INPUT": TEXT_MAIN,
    "SCROLL": BG_CARD,
    "BUTTON": (TEXT_MAIN, ACCENT_FILTER),
    "PROGRESS": (ACCENT_INCOME, BG_CARD),
    "BORDER": 0,
    "SLIDER_DEPTH": 0,
    "PROGRESS_DEPTH": 0,
}

sg.theme_add_new("SoftCyberpunk", THEME_SOFT_CYBER)
sg.theme("SoftCyberpunk")


def _construir_filas_y_colores(gestor, movimientos):
    """Prepara las filas para la tabla y la lista de colores por fila."""
    filas = []
    colores_filas = []
    for idx, mov in enumerate(movimientos):
        filas.append([
            mov.fecha,
            mov.titulo,
            f"${mov.monto_con_signo():.2f}",
            mov.categoria,
            mov.tipo,
        ])
        color = gestor.obtener_color_categoria(mov.categoria)
        colores_filas.append((idx, "#1E1B2E", color))
    return filas, colores_filas


def ventana_agregar_categoria(gestor):
    layout = [
        [sg.Text("Nueva Categoría", font=("Helvetica", 13, "bold"), text_color=ACCENT_CAT)],
        [
            sg.Text("Nombre:", size=(12, 1)),
            sg.Input(key="-NOMBRE-", size=(24, 1)),
        ],
        [
            sg.Text("Color:", size=(12, 1)),
            sg.Input("#9B72CF", key="-COLOR-", size=(10, 1), readonly=True),
            sg.ColorChooserButton(
                "Elegir Color",
                target="-COLOR-",
                button_color=(BG_MAIN, ACCENT_CAT),
            ),
        ],
        [sg.Text("")],
        [
            sg.Button("Guardar", button_color=(BG_MAIN, ACCENT_INCOME), size=(10, 1)),
            sg.Button("Cancelar", button_color=(TEXT_MAIN, BG_CARD), size=(10, 1)),
        ],
    ]
    window = sg.Window("Agregar Categoría", layout, modal=True, element_padding=(6, 6))

    while True:
        event, values = window.read()
        if event in (sg.WIN_CLOSED, "Cancelar"):
            break
        if event == "Guardar":
            try:
                gestor.agregar_categoria(values["-NOMBRE-"], values["-COLOR-"])
                sg.popup("Categoría agregada exitosamente.", title="Listo")
                break
            except ValueError as err:
                sg.popup_error(str(err), title="Error")

    window.close()


def ventana_agregar_movimiento(gestor, tipo):
    if not gestor.categorias:
        sg.popup_error(
            f"No hay categorías disponibles.\n"
            f"Por favor agregue una categoría antes de registrar un {tipo.lower()}.",
            title="Sin categorías",
        )
        return

    hoy = datetime.today().strftime("%d/%m/%Y")
    nombres_cats = gestor.obtener_nombres_categorias()
    color_titulo = ACCENT_INCOME if tipo == "Ingreso" else ACCENT_EXPENSE

    layout = [
        [sg.Text(f"Registrar {tipo}", font=("Helvetica", 13, "bold"), text_color=color_titulo)],
        [sg.Text("Título:", size=(18, 1)), sg.Input(key="-TITULO-", size=(24, 1))],
        [sg.Text("Monto ($):", size=(18, 1)), sg.Input(key="-MONTO-", size=(24, 1))],
        [
            sg.Text("Categoría:", size=(18, 1)),
            sg.Combo(
                nombres_cats,
                default_value=nombres_cats[0],
                readonly=True,
                key="-CAT-",
                size=(22, 1),
                background_color=BG_CARD,
                text_color=TEXT_MAIN,
            ),
        ],
        [sg.Text("Fecha (dd/mm/yyyy):", size=(18, 1)), sg.Input(hoy, key="-FECHA-", size=(15, 1))],
        [sg.Text("")],
        [
            sg.Button("Guardar", button_color=(BG_MAIN, color_titulo), size=(10, 1)),
            sg.Button("Cancelar", button_color=(TEXT_MAIN, BG_CARD), size=(10, 1)),
        ],
    ]
    window = sg.Window(f"Agregar {tipo}", layout, modal=True, element_padding=(6, 6))

    while True:
        event, values = window.read()
        if event in (sg.WIN_CLOSED, "Cancelar"):
            break
        if event == "Guardar":
            try:
                gestor.agregar_movimiento(
                    titulo=values["-TITULO-"],
                    monto=values["-MONTO-"],
                    categoria=values["-CAT-"],
                    tipo=tipo,
                    fecha=values["-FECHA-"],
                )
                sg.popup(f"{tipo} registrado correctamente.", title="Listo")
                break
            except ValueError as err:
                sg.popup_error(str(err), title="Error")

    window.close()


def ejecutar_app(gestor):
    movimientos_actuales = gestor.movimientos
    filas, colores = _construir_filas_y_colores(gestor, movimientos_actuales)
    totales = gestor.calcular_totales(movimientos_actuales)

    encabezados = ["Fecha", "Título", "Monto", "Categoría", "Tipo"]

    layout = [
        [
            sg.Text(
                "⚡ Gestor de Finanzas Personales",
                font=("Helvetica", 18, "bold"),
                text_color=ACCENT_CSV,
                pad=((10, 10), (14, 4)),
            )
        ],
        [
            sg.Text(
                "Control de ingresos, gastos y balance en un solo lugar",
                font=("Helvetica", 10),
                text_color=TEXT_MUTED,
                pad=((10, 10), (0, 12)),
            )
        ],
        [
            sg.Button(
                "+ Categoría",
                key="Agregar Categoría",
                button_color=(BG_MAIN, ACCENT_CAT),
                font=("Helvetica", 10, "bold"),
                size=(13, 1),
            ),
            sg.Button(
                "+ Ingreso",
                key="Agregar Ingreso",
                button_color=(BG_MAIN, ACCENT_INCOME),
                font=("Helvetica", 10, "bold"),
                size=(12, 1),
            ),
            sg.Button(
                "- Gasto",
                key="Agregar Gasto",
                button_color=(BG_MAIN, ACCENT_EXPENSE),
                font=("Helvetica", 10, "bold"),
                size=(12, 1),
            ),
            sg.Push(),
            sg.Button(
                "Exportar CSV",
                key="Exportar a CSV",
                button_color=(BG_MAIN, ACCENT_CSV),
                font=("Helvetica", 10, "bold"),
                size=(13, 1),
            ),
        ],
        [sg.HorizontalSeparator(color=BG_CARD, pad=(0, 10))],
        [
            sg.Text("Desde:", text_color=TEXT_MUTED),
            sg.Input(key="-INICIO-", size=(11, 1)),
            sg.Text("Hasta:", text_color=TEXT_MUTED),
            sg.Input(key="-FIN-", size=(11, 1)),
            sg.Button("Filtrar", button_color=(TEXT_MAIN, ACCENT_FILTER), size=(8, 1)),
            sg.Button("Mostrar Todos", button_color=(TEXT_MAIN, BG_CARD), size=(12, 1)),
        ],
        [
            sg.Table(
                values=filas,
                headings=encabezados,
                key="-TABLA-",
                auto_size_columns=False,
                col_widths=[12, 24, 12, 16, 10],
                justification="center",
                num_rows=12,
                row_colors=colores,
                background_color=BG_CARD,
                text_color=TEXT_MAIN,
                header_background_color="#352F52",
                header_text_color=ACCENT_CSV,
                selected_row_colors=(BG_MAIN, ACCENT_CAT),
                alternating_row_color="#242038",
                row_height=26,
                expand_x=True,
                expand_y=True,
                pad=((10, 10), (10, 10)),
            )
        ],
        [
            sg.Text(
                f"Ingresos: ${totales['ingresos']:.2f}",
                key="-RES-ING-",
                font=("Helvetica", 11, "bold"),
                text_color=ACCENT_INCOME,
                pad=((10, 20), (4, 12)),
            ),
            sg.Text(
                f"Gastos: ${totales['gastos']:.2f}",
                key="-RES-GAS-",
                font=("Helvetica", 11, "bold"),
                text_color=ACCENT_EXPENSE,
                pad=((0, 20), (4, 12)),
            ),
            sg.Text(
                f"Balance Neto: ${totales['balance']:.2f}",
                key="-RES-BAL-",
                font=("Helvetica", 11, "bold"),
                text_color=ACCENT_CSV,
                pad=((0, 10), (4, 12)),
            ),
        ],
    ]

    window = sg.Window(
        "Gestor de Finanzas Personales",
        layout,
        finalize=True,
        resizable=True,
        margins=(14, 10),
    )

    def refrescar_tabla(lista_movs):
        nuevas_filas, nuevos_colores = _construir_filas_y_colores(gestor, lista_movs)
        window["-TABLA-"].update(values=nuevas_filas, row_colors=nuevos_colores)
        t = gestor.calcular_totales(lista_movs)
        window["-RES-ING-"].update(f"Ingresos: ${t['ingresos']:.2f}")
        window["-RES-GAS-"].update(f"Gastos: ${t['gastos']:.2f}")
        window["-RES-BAL-"].update(f"Balance Neto: ${t['balance']:.2f}")

    while True:
        event, values = window.read()

        if event == sg.WIN_CLOSED:
            break

        elif event == "Agregar Categoría":
            ventana_agregar_categoria(gestor)

        elif event == "Agregar Ingreso":
            ventana_agregar_movimiento(gestor, "Ingreso")
            movimientos_actuales = gestor.movimientos
            refrescar_tabla(movimientos_actuales)

        elif event == "Agregar Gasto":
            ventana_agregar_movimiento(gestor, "Gasto")
            movimientos_actuales = gestor.movimientos
            refrescar_tabla(movimientos_actuales)

        elif event == "Filtrar":
            try:
                movimientos_actuales = gestor.filtrar_por_fechas(
                    values["-INICIO-"], values["-FIN-"]
                )
                refrescar_tabla(movimientos_actuales)
            except ValueError as err:
                sg.popup_error(str(err), title="Error de filtro")

        elif event == "Mostrar Todos":
            movimientos_actuales = gestor.movimientos
            refrescar_tabla(movimientos_actuales)

        elif event == "Exportar a CSV":
            ruta = sg.popup_get_file(
                "Guardar reporte CSV como",
                save_as=True,
                default_extension=".csv",
                file_types=(("CSV Files", "*.csv"),),
            )
            if ruta:
                exportar_a_csv(
                    ruta,
                    movimientos_actuales,
                    gestor.calcular_totales(movimientos_actuales),
                )
                sg.popup(f"Reporte exportado en:\n{ruta}", title="Exportación exitosa")

    window.close()
    