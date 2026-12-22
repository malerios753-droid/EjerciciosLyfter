import csv
import json
import os


def guardar_datos(ruta_archivo, categorias, movimientos):
    """Guarda categorías y movimientos en un archivo JSON."""
    os.makedirs(os.path.dirname(ruta_archivo), exist_ok=True)
    data = {
        "categorias": [c.to_dict() for c in categorias],
        "movimientos": [m.to_dict() for m in movimientos],
    }
    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        json.dump(data, archivo, indent=4, ensure_ascii=False)


def cargar_datos(ruta_archivo):
    """Carga los diccionarios de categorías y movimientos si el archivo existe."""
    if not os.path.exists(ruta_archivo):
        return [], []
    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        data = json.load(archivo)
    return data.get("categorias", []), data.get("movimientos", [])


def exportar_a_csv(ruta_csv, movimientos, totales):
    """Genera un archivo CSV con todos los movimientos y los totales al final."""
    with open(ruta_csv, "w", newline="", encoding="utf-8") as archivo:
        writer = csv.writer(archivo)
        writer.writerow(["Fecha", "Título", "Monto", "Categoría", "Tipo"])
        for mov in movimientos:
            writer.writerow([
                mov.fecha,
                mov.titulo,
                f"{mov.monto_con_signo():.2f}",
                mov.categoria,
                mov.tipo,
            ])
        writer.writerow([])
        writer.writerow(["Totales:"])
        writer.writerow(["Ingresos", f"{totales['ingresos']:.2f}"])
        writer.writerow(["Gastos", f"{totales['gastos']:.2f}"])
        writer.writerow(["Balance Neto", f"{totales['balance']:.2f}"])