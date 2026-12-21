from datetime import datetime, timezone


def evaluar_rendimiento_nodo(matriz_paquetes):
    """Retorna porcentaje o None, diagnóstico y hora UTC."""
    hora = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
    try:
        p = matriz_paquetes["perdidos"]
        t = matriz_paquetes["totales"]
        if type(p) is not int or type(t) is not int:
            raise TypeError("contador inválido")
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
    return None, estado, hora


