import pytest
from logica import GestorFinanzas, validar_fecha


def crear_gestor_en_memoria():
    """Crea un gestor sin archivo en disco para pruebas rápidas y limpias."""
    return GestorFinanzas(ruta_datos=None)


def test_agregar_categoria_valida():
    gestor = crear_gestor_en_memoria()
    cat = gestor.agregar_categoria("Comida", "#FFA500")
    assert cat.nombre == "Comida"
    assert cat.color == "#FFA500"
    assert len(gestor.categorias) == 1


def test_agregar_categoria_duplicada_lanza_error():
    gestor = crear_gestor_en_memoria()
    gestor.agregar_categoria("Transporte")
    with pytest.raises(ValueError):
        gestor.agregar_categoria("transporte")


def test_agregar_movimiento_sin_categorias_lanza_error():
    gestor = crear_gestor_en_memoria()
    with pytest.raises(ValueError):
        gestor.agregar_movimiento("Café", 5, "Comida", "Gasto", "01/07/2025")


def test_agregar_ingreso_y_gasto_validos():
    gestor = crear_gestor_en_memoria()
    gestor.agregar_categoria("Trabajo")
    gestor.agregar_categoria("Comida")

    ing = gestor.agregar_movimiento("Salario", 1000, "Trabajo", "Ingreso", "01/07/2025")
    gas = gestor.agregar_movimiento("Almuerzo", 25, "Comida", "Gasto", "02/07/2025")

    assert ing.monto_con_signo() == 1000.0
    assert gas.monto_con_signo() == -25.0


def test_agregar_movimiento_monto_negativo_o_cero_lanza_error():
    gestor = crear_gestor_en_memoria()
    gestor.agregar_categoria("Comida")
    with pytest.raises(ValueError):
        gestor.agregar_movimiento("Pizza", -10, "Comida", "Gasto", "01/07/2025")
    with pytest.raises(ValueError):
        gestor.agregar_movimiento("Pizza", 0, "Comida", "Gasto", "01/07/2025")


def test_validar_fecha_formato_invalido():
    with pytest.raises(ValueError):
        validar_fecha("2025-07-01")


def test_validar_fecha_futura_lanza_error():
    with pytest.raises(ValueError):
        validar_fecha("31/12/2099", permitir_futura=False)


def test_filtrar_por_rango_de_fechas():
    gestor = crear_gestor_en_memoria()
    gestor.agregar_categoria("General")
    gestor.agregar_movimiento("Salario", 1000, "General", "Ingreso", "02/07/2025")
    gestor.agregar_movimiento("Comida", 20, "General", "Gasto", "03/07/2025")
    gestor.agregar_movimiento("Ropa", 50, "General", "Gasto", "12/07/2025")

    resultado = gestor.filtrar_por_fechas("01/07/2025", "10/07/2025")
    assert len(resultado) == 2
    assert resultado[0].titulo == "Salario"
    assert resultado[1].titulo == "Comida"


def test_calcular_totales():
    gestor = crear_gestor_en_memoria()
    gestor.agregar_categoria("General")
    gestor.agregar_movimiento("Salario", 1200, "General", "Ingreso", "01/07/2025")
    gestor.agregar_movimiento("Comida", 100, "General", "Gasto", "02/07/2025")

    totales = gestor.calcular_totales()
    assert totales["ingresos"] == 1200.0
    assert totales["gastos"] == 100.0
    assert totales["balance"] == 1100.0


def test_obtener_color_categoria():
    gestor = crear_gestor_en_memoria()
    gestor.agregar_categoria("Comida", "#FFA500")
    assert gestor.obtener_color_categoria("Comida") == "#FFA500"
    assert gestor.obtener_color_categoria("NoExiste") == "#FFFFFF"