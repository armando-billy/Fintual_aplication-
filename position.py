from stock import Stock

class Position():
    def __init__(self, accion: Stock, cantidad: float):
        if not isinstance(accion, Stock):
            raise TypeError("accion debe ser una instancia de stock")
        if not isinstance(cantidad, (int, float)):
            raise TypeError("cantidad debe ser un número (int o float)")
        if cantidad < 0:
            raise ValueError("cantidad no puede ser negativa")
        
        self.accion = accion
        self.cantidad = float(cantidad)


    def valor_de_mercado(self) -> float:
        return self.accion.current_price() * self.cantidad