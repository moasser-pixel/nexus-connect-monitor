from perdida import evaluar_rendimiento_nodo

casos = [
    ({"totales": 0, "perdidos": 50}, None, "ZeroDivisionError"),
    ({"paquetes_totales": 100}, None, "KeyError 'perdidos'"),
    ({"totales": 100, "perdidos": None}, None, "TypeError"),
    ({"totales": 5, "perdidos": 6}, None, "ValueError"),
    ([], None, "TypeError"),
    ({"totales": 200, "perdidos": 3}, 1.5, "OK"),
]
for i, (datos, esperado, tipo) in enumerate(casos, 1):
    tasa, estado, hora = evaluar_rendimiento_nodo(datos)
    assert (tasa, estado) == (esperado, tipo)
    valor = "N/D" if tasa is None else f"{tasa:.2f}%"
    print(hora, f"P{i}", estado, valor)
print("6 de 6 pruebas superadas")
