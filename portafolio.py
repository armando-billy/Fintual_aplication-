from position import Position

class Portafolio():

    def __init__(self, posiciones=None, asignacion_objetivo=None):

        # Bloque: Validación de entradas
        if posiciones is None:
            posiciones = []
        if asignacion_objetivo is None:
            asignacion_objetivo = {}

        if not posiciones or len(posiciones) < 2:
            raise ValueError("Posiciones debe contener al menos 2 posiciones.")
        
        for reg in posiciones:
            if not isinstance(reg, Position):
                raise TypeError("Cada elemento en posiciones debe ser una instancia de la clase Position.")
        
        if not asignacion_objetivo or len(asignacion_objetivo) < 2:
            raise ValueError("Asignacion_objetivo debe contener al menos 2 objetivos.")
        
    
        stocks_actuales = {pos.accion.name for pos in posiciones}
        stocks_objetivo = set(asignacion_objetivo.keys())

        faltantes = stocks_actuales - stocks_objetivo
        if faltantes:
            raise ValueError(
                "Los siguientes stocks existentes no están en asignacion_objetivo: {}".format(faltantes)
            )

        # Validar claves y valores de la asignación objetivo
        for key, value in asignacion_objetivo.items():
            if not isinstance(key, str):
                raise TypeError("Cada clave en asignacion_objetivo debe ser el nombre (str) de un stock.")
            
            if not isinstance(value, (int, float)):
                raise TypeError("Cada valor en asignacion_objetivo debe ser un número (int o float).")
            
            if value < 0:
                raise ValueError("El porcentaje objetivo para '{}' no puede ser negativo.".format(key))


        # Validar que la suma de los porcentajes sea 1.0
        suma_porcentajes = sum(asignacion_objetivo.values())
        # Los valores de asignacion_objetivo deben sumar 1.0 (ej. 0.4 + 0.6)
        if abs(suma_porcentajes - 1.0) > 0.000001:
            raise ValueError("La suma de los porcentajes en asignacion_objetivo debe ser 1.0. Actualmente es {}.".format(suma_porcentajes))
        
        # Asignación de atributos
        self.posiciones = posiciones
        self.asignacion_objetivo = asignacion_objetivo


    def valor_total(self):
        """ Devuelve el valor total actual del Portafolio."""
        return sum(pos.valor_de_mercado() for pos in self.posiciones)


    def rebalancear(self):
        """
        Devuelve, por acción, el monto monetario a comprar (positivo)
        o vender (negativo) para alcanzar la asignación objetivo.
        """

        # 1. Calcular el valor total del portafolio
        valor_total = self.valor_total()

        # 2. Calcular el valor actual de cada acción en el portafolio
        valores_actuales = {}
        for pos in self.posiciones:
            nombre = pos.accion.name
            valores_actuales[nombre] = valores_actuales.get(nombre, 0) + pos.valor_de_mercado()

        # 3. Para cada acción en la asignación objetivo, calcular el monto a comprar/vender
        recomendaciones = {}
        for nombre_accion, porcentaje_objetivo in self.asignacion_objetivo.items():
            valor_objetivo = valor_total * porcentaje_objetivo
            valor_actual = valores_actuales.get(nombre_accion, 0)
            recomendaciones[nombre_accion] = valor_objetivo - valor_actual

        return recomendaciones