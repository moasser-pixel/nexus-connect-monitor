from datetime import datetime, timezone


def evaluar_rendimiento_nodo(matriz_paquetes):
    """Retorna porcentaje o None, diagnóstico y hora UTC."""
    # La hora se toma antes de validar para fechar también los errores.
    hora = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
    try:
        p = matriz_paquetes["perdidos"]
        t = matriz_paquetes["totales"]
        if type(p) is not int or type(t) is not int:
            raise TypeError("contador inválido")
        # Un total cero no permite calcular una tasa.
        if t == 0:
            raise ZeroDivisionError("total cero")
        if not 0 <= p <= t:
            raise ValueError("conteo incoherente")
        return 100 * (p / t), "OK", hora
    except ZeroDivisionError:
        estado = "ZeroDivisionError"
    except KeyError as error:
        estado = f"KeyError {error}"
    except (TypeError, ValueError) as error:
        estado = type(error).__name__
    # None evita confundir un dato ausente con 0 % de pérdida.
    return None, estado, hora
