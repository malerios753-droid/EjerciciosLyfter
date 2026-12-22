from datetime import datetime
import FreeSimpleGUI as sg
from persistencia import exportar_a_csv


def _construir_filas_y_colores(gestor, movimientos):
    """Prepara las filas para la tabla y la lista de colores por fila."""
    filas = []
    colores_filas = []
    for idx, mov in enumerate(movimientos):
        filas.append([
            mov.fecha,
            mov.titulo,
            f"₡{mov.monto_con_signo():.2f}",
            mov.categoria,
            mov.tipo,
        ])
        color = gestor.obtener_color_categoria(mov.categoria)
        colores_filas.append((idx, color))
    return filas, colores_filas


def ventana_agregar_categoria(gestor):
    layout = [
        [sg.Text("Nombre de la categoría:"), sg.Input(key="-NOMBRE-", size=(25, 1))],
        [
            sg.Text("Color de fondo:"),
            sg.Input("#FFA500", key="-COLOR-", size=(10, 1), readonly=True),
            sg.ColorChooserButton("Elegir Color", target="-COLOR-"),
        ],
        [sg.Button("Guardar"), sg.Button("Cancelar")],
    ]
    window = sg.Window("Agregar Categoría", layout, modal=True)

    while True:
        event, values = window.read()
        if event in (sg.WIN_CLOSED, "Cancelar"):
            break
        if event == "Guardar":
            try:
                gestor.agregar_categoria(values["-NOMBRE-"], values["-COLOR-"])
                sg.popup("Categoría agregada exitosamente.")
                break
            except ValueError as err:
                sg.popup_error(str(err))

    window.close()


def ventana_agregar_movimiento(gestor, tipo):
    if not gestor.categorias:
        sg.popup_error(
            f"No hay categorías disponibles.\n"
            f"Por favor agregue una categoría antes de registrar un {tipo.lower()}."
        )
        return

    hoy = datetime.today().strftime("%d/%m/%Y")
    nombres_cats = gestor.obtener_nombres_categorias()

    layout = [
        [sg.Text("Título:"), sg.Input(key="-TITULO-", size=(25, 1))],
        [sg.Text("Monto:"), sg.Input(key="-MONTO-", size=(25, 1))],
        [
            sg.Text("Categoría:"),
            sg.Combo(nombres_cats, default_value=nombres_cats[0], readonly=True, key="-CAT-", size=(23, 1)),
        ],
        [sg.Text("Fecha (dd/mm/yyyy):"), sg.Input(hoy, key="-FECHA-", size=(15, 1))],
        [sg.Button("Guardar"), sg.Button("Cancelar")],
    ]
    window = sg.Window(f"Agregar {tipo}", layout, modal=True)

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
                sg.popup(f"{tipo} registrado correctamente.")
                break
            except ValueError as err:
                sg.popup_error(str(err))

    window.close()


def ejecutar_app(gestor):
    sg.theme("LightGrey1")
    movimientos_actuales = gestor.movimientos
    filas, colores = _construir_filas_y_colores(gestor, movimientos_actuales)
    totales = gestor.calcular_totales(movimientos_actuales)

    encabezados = ["Fecha", "Título", "Monto", "Categoría", "Tipo"]

    layout = [
        [sg.Text("Gestor de Finanzas Personales", font=("Helvetica", 16, "bold"))],
        [
            sg.Button("Agregar Categoría"),
            sg.Button("Agregar Ingreso"),
            sg.Button("Agregar Gasto"),
            sg.Button("Exportar a CSV"),
        ],
        [
            sg.Text("Fecha inicio:"), sg.Input(key="-INICIO-", size=(12, 1)),
            sg.Text("Fecha fin:"), sg.Input(key="-FIN-", size=(12, 1)),
            sg.Button("Filtrar"),
            sg.Button("Mostrar Todos"),
        ],
        [
            sg.Table(
                values=filas,
                headings=encabezados,
                key="-TABLA-",
                auto_size_columns=False,
                col_widths=[12, 22, 12, 16, 10],
                justification="center",
                num_rows=12,
                row_colors=colores,
                expand_x=True,
                expand_y=True,
            )
        ],
        [
            sg.Text(
                f"Ingresos: ₡{totales['ingresos']:.2f}   |   "
                f"Gastos: ₡{totales['gastos']:.2f}   |   "
                f"Balance Neto: ₡{totales['balance']:.2f}",
                key="-RESUMEN-",
                font=("Helvetica", 11, "bold"),
            )
        ],
    ]

    window = sg.Window("Gestor de Finanzas Personales", layout, finalize=True)

    def refrescar_tabla(lista_movs):
        nuevas_filas, nuevos_colores = _construir_filas_y_colores(gestor, lista_movs)
        window["-TABLA-"].update(values=nuevas_filas, row_colors=nuevos_colores)
        t = gestor.calcular_totales(lista_movs)
        window["-RESUMEN-"].update(
            f"Ingresos: ₡{t['ingresos']:.2f}   |   "
            f"Gastos: ₡{t['gastos']:.2f}   |   "
            f"Balance Neto: ₡{t['balance']:.2f}"
        )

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
                sg.popup_error(str(err))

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
                sg.popup(f"Reporte exportado en:\n{ruta}")

    window.close()