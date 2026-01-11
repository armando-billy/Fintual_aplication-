from stock import Stock
from position import Position
from portafolio import Portafolio


def main():
    # 1. Crear acciones (precio = último valor disponible)
    meta = Stock(name="META", precio_actual=100.0)
    aapl = Stock(name="AAPL", precio_actual=200.0)

    # 2. Crear posiciones actuales del Portafolio
    # Ejemplo:
        # - 5 acciones de META (5 * 100 = 500)
        # - 2 acciones de AAPL (2 * 200 = 400)
    pos_meta = Position(accion=meta, cantidad=5)
    pos_aapl = Position(accion=aapl, cantidad=2)

    posiciones = [pos_meta, pos_aapl]

    # 3. Definir asignación objetivo (proporciones normalizadas)
    # Queremos 40% META y 60% AAPL
    asignacion_objetivo = {
        "META": 0.0,
        "AAPL": 0.6,
        "GOOGL": 0.1,
        "MSFT": 0.3
    }

    # 4. Crear el Portafolio
    portfolio = Portafolio(
        posiciones=posiciones,
        asignacion_objetivo=asignacion_objetivo
    )

    # 5. Mostrar valor total actual
    print("Valor total del Portafolio:", portfolio.valor_total())

    # 6. Ejecutar rebalanceo
    recomendaciones = portfolio.rebalancear()

    # 7. Mostrar recomendaciones
    print("\nRecomendaciones de rebalanceo:")
    for accion, monto in recomendaciones.items():
        if monto > 0:
            print("Comprar ${:.2f} de {}".format(monto, accion))
        elif monto < 0:
            print("Vender ${:.2f} de {}".format(abs(monto), accion))
        else:
            print("No hacer cambios en {}".format(accion))


if __name__ == "__main__":
    main()