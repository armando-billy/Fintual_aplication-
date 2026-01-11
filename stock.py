class Stock():

    def __init__(self, name: str, precio_actual: float):
        if not isinstance(name, str):
            raise TypeError("name debe ser un str")
        if not isinstance(precio_actual, (float, int)):
            raise TypeError("precio_actual debe ser un float")
        self.name = name
        self.precio_actual = float(precio_actual)


    def current_price(self) -> float:
        return self.precio_actual