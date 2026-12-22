from interfaces import ejecutar_app
from logica import GestorFinanzas

if __name__ == "__main__":
    gestor = GestorFinanzas("data/finanzas.json")
    ejecutar_app(gestor)