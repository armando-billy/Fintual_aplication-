Converzación con GPT ->  https://chatgpt.com/share/696331a7-34a0-8004-bbe0-e9ac40dc8445

### Módulo de Gestión de Portafolio ###

    # Descripción del Problema

        Se está construyendo un módulo de gestión de portafolio como parte de una aplicación personal de inversiones y trading.

        El objetivo es modelar un portafolio compuesto por varias posiciones de acciones y proporcionar un mecanismo de 
        rebalanceo basado en una asignación objetivo.

    # Supuestos

        - Los precios representan el último valor disponible durante la ejecución del proceso de rebalanceo.
        - Se permiten acciones fraccionadas.
        - El proceso de rebalanceo no ejecuta operaciones reales, únicamente devuelve recomendaciones de compra y venta.
        - No se considera persistencia, interfaz gráfica ni consumo de APIs externas, ya que están fuera del alcance de este ejercicio.

    # Descripción del Diseño

        - La solución modela el portafolio utilizando tres clases:

        ## Portafolio

            Representa el portafolio completo y es responsable de calcular su valor total y generar las recomendaciones de rebalanceo.

            Atributos:
                - posiciones: (Lst) Lista de posiciones actuales de acciones.
                - asignacion_objetivo: (DICT) Distribución deseada del portafolio expresada en proporciones normalizadas por acción 
                    (por ejemplo: 40% META, 60% AAPL).

                    # Aqui existirá una estructura: llave (name accion) - Valor (decimal)
                        META: 0.4
                        AAPL: 0.6   
                    # Valida que la suma de proporciones sea aproximadamente 1.0
                        sum ≈ 1.0
                    # La asignación objetivo puede incluir acciones que no existen actualmente en el portafolio, 
                        así como llevar posiciones existentes a un objetivo de 0%.

            Métodos:
                - valor_total():
                    Calcula el valor total actual del portafolio.
                - rebalancear():
                    Compara la distribución actual del portafolio contra la asignación objetivo y devuelve las recomendaciones 
                    necesarias de compra o venta para alcanzar el balance deseado.

        ## Posicion

            Representa cuánto se tiene de una acción.

            Atributos:
                - accion: Referencia a una instancia de Accion.
                - cantidad: Número de acciones mantenidas (se permiten fracciones).

            Métodos:
                - valor_de_mercado():
                    Calcula el valor total de la acción contenida (precio acción * cantidad de dicha acción).

        ## Accion

            Representa la acción en si misma, nombre y precio al momento.

            Atributos:
                - name: Identificador de la acción (ej. META, AAPL).
                - precio_actual: Último precio disponible de la acción.

            Métodos:
            - current_price(): Retorna el último precio disponible de la acción.

    # Lógica de Rebalanceo

        1.- Se calcula el valor total del portafolio.

        2.- Se determina el valor objetivo de cada acción según la asignación deseada.

        3.- Se compara el valor objetivo con el valor actual de cada posición.

        4.- El método rebalancear() devuelve una estructura que indica, por acción, 
            el monto monetario a comprar o vender para alcanzar la asignación objetivo:
            
            dict[str, float]

            - META: -100
            - AAPL: +100

        No se ejecuta ninguna operación real como parte del proceso.

    Notas
    - La solicitud menciona un método “Current Price” que recibe el último precio disponible.
        En esta implementación, el último precio disponible se proporciona al momento de instanciar el objeto Stock, y el método
        current_price() simplemente retorna dicho valor.

        Este enfoque evita mezclar responsabilidades relacionadas con la actualización de precios con la lógica del portafolio, 
        manteniendo el modelo simple, claro y enfocado en el dominio del problema.
        
    - El enfoque principal de esta implementación es el modelado acorde a lo solicitado y una separación clara de responsabilidades.

    - El diseño evita desarrollo de features no solicitadas explícitamente ya que creo que esto ayuda a optimizar tiempo y recuros evitando costos 
        inecesarios y afectar el flujo de trabajo del equipo duplicando desarrollo.
        
        Esto deja espacio para futuros desarrollos que permitirían tener una funcionalidad completa con:
            - Persistencia
            - Apis
            - Interfaces de usuario