from datetime import datetime


class Categoria:
    def __init__(self, nombre, color="#D3D3D3"):
        self.nombre = nombre.strip()
        self.color = color

    def to_dict(self):
        return {
            "nombre": self.nombre,
            "color": self.color,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(nombre=data["nombre"], color=data.get("color", "#D3D3D3"))


class Movimiento:
    def __init__(self, titulo, monto, categoria, tipo, fecha=None):
        self.titulo = titulo.strip()
        self.monto = float(monto)
        self.categoria = categoria.strip()
        self.tipo = tipo  # "Ingreso" o "Gasto"
        if fecha is None:
            self.fecha = datetime.today().strftime("%d/%m/%Y")
        else:
            self.fecha = fecha.strip()

    def monto_con_signo(self):
        """Retorna el monto positivo si es Ingreso o negativo si es Gasto."""
        return self.monto if self.tipo == "Ingreso" else -abs(self.monto)

    def to_dict(self):
        return {
            "titulo": self.titulo,
            "monto": self.monto,
            "categoria": self.categoria,
            "tipo": self.tipo,
            "fecha": self.fecha,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            titulo=data["titulo"],
            monto=data["monto"],
            categoria=data["categoria"],
            tipo=data["tipo"],
            fecha=data["fecha"],
        )