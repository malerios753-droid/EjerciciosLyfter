from datetime import datetime
from modelos import Categoria, Movimiento
from persistencia import cargar_datos, guardar_datos


def validar_fecha(fecha_str, permitir_futura=False):
    """Valida que la fecha tenga formato dd/mm/yyyy y opcionalmente que no sea futura."""
    try:
        fecha_obj = datetime.strptime(fecha_str.strip(), "%d/%m/%Y")
    except ValueError:
        raise ValueError("Formato de fecha inválido (use dd/mm/yyyy)")

    if not permitir_futura and fecha_obj.date() > datetime.today().date():
        raise ValueError("La fecha no puede ser en el futuro")

    return fecha_obj


class GestorFinanzas:
    def __init__(self, ruta_datos="data/finanzas.json"):
        self.ruta_datos = ruta_datos
        self.categorias = []
        self.movimientos = []
        if self.ruta_datos:
            self.cargar()

    def cargar(self):
        cats_data, movs_data = cargar_datos(self.ruta_datos)
        self.categorias = [Categoria.from_dict(c) for c in cats_data]
        self.movimientos = [Movimiento.from_dict(m) for m in movs_data]

    def guardar(self):
        if self.ruta_datos:
            guardar_datos(self.ruta_datos, self.categorias, self.movimientos)

    def agregar_categoria(self, nombre, color="#D3D3D3"):
        nombre_limpio = nombre.strip()
        if not nombre_limpio:
            raise ValueError("El nombre de la categoría no puede estar vacío")
        if any(c.nombre.lower() == nombre_limpio.lower() for c in self.categorias):
            raise ValueError(f"La categoría '{nombre_limpio}' ya existe")

        nueva = Categoria(nombre_limpio, color or "#D3D3D3")
        self.categorias.append(nueva)
        self.guardar()
        return nueva

    def obtener_nombres_categorias(self):
        return [c.nombre for c in self.categorias]

    def obtener_color_categoria(self, nombre_categoria):
        for c in self.categorias:
            if c.nombre.lower() == nombre_categoria.lower():
                return c.color
        return "#FFFFFF"

    def agregar_movimiento(self, titulo, monto, categoria, tipo, fecha=None):
        if not self.categorias:
            raise ValueError("Debe agregar al menos una categoría antes de registrar un movimiento")

        titulo_limpio = titulo.strip()
        if not titulo_limpio:
            raise ValueError("El título no puede estar vacío")

        try:
            monto_num = float(monto)
        except (ValueError, TypeError):
            raise ValueError("El monto debe ser un número válido")

        if monto_num <= 0:
            raise ValueError("El monto debe ser mayor que cero")

        if categoria not in self.obtener_nombres_categorias():
            raise ValueError("La categoría seleccionada no existe")

        if tipo not in ("Ingreso", "Gasto"):
            raise ValueError("El tipo debe ser 'Ingreso' o 'Gasto'")

        if fecha is None:
            fecha = datetime.today().strftime("%d/%m/%Y")
        else:
            validar_fecha(fecha, permitir_futura=False)

        nuevo = Movimiento(titulo_limpio, monto_num, categoria, tipo, fecha)
        self.movimientos.append(nuevo)
        self.guardar()
        return nuevo

    def filtrar_por_fechas(self, fecha_inicio_str, fecha_fin_str):
        inicio = validar_fecha(fecha_inicio_str, permitir_futura=True)
        fin = validar_fecha(fecha_fin_str, permitir_futura=True)

        if inicio > fin:
            raise ValueError("La fecha de inicio no puede ser mayor que la fecha de fin")

        filtrados = []
        for mov in self.movimientos:
            fecha_mov = datetime.strptime(mov.fecha, "%d/%m/%Y")
            if inicio <= fecha_mov <= fin:
                filtrados.append(mov)
        return filtrados

    def calcular_totales(self, lista_movimientos=None):
        movs = self.movimientos if lista_movimientos is None else lista_movimientos
        ingresos = sum(m.monto for m in movs if m.tipo == "Ingreso")
        gastos = sum(m.monto for m in movs if m.tipo == "Gasto")
        return {
            "ingresos": ingresos,
            "gastos": gastos,
            "balance": ingresos - gastos,
        }