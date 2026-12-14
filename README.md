# TESI2105_Programa_Evolutivo_ReyesJuan
Programa: BoriTech - Control de Inventario Electrónico

Problema que atiende: Evita tener que sacar cuentas a mano o en calculadora al recibir mercancía, reduciendo los errores al calcular totales, impuestos y descuentos.

Usuario principal: El personal de almacén, encargados de inventario o dueños de pequeños negocios de tecnología.

Descripción del programa: Este programa es una herramienta sencilla para registrar la entrada de equipos electrónicos a un negocio de manera rápida. El usuario solo tiene que ingresar el nombre del equipo, cuántas unidades llegaron y el precio individual. Con esos datos, la aplicación hace los números por sí sola: verifica que los datos no estén en negativo, calcula el impuesto del IVU y aplica un descuento si la compra es grande. Además, permite seguir metiendo más artículos seguidos sin que se cierre la pantalla y al final saca un recibo bien detallado con todo lo que se gastó.

## Evolución de versiones
Versión 1 (v1.0): entrada secuencial del nombre del equipo, precio y cantidad, conversión a float e int, cálculo de subtotal, IVU del 11.5% (0.115) y total, más impresión del resumen en consola.   

Versión 2 (v2.0): agrega un ciclo while (s/n) para registrar varios equipos seguidos, valida que precio y cantidad sean mayores que cero (> 0) y aplica un 5% de descuento cuando el subtotal supera los $500.  

Versión 3 (v3.0): divide el código en funciones (solicitar_datos_equipo, calcular_totales_inventario, mostrar_resumen y procesar_registro) y usa if __name__ == "__main__": para organizar el flujo principal.   

Versión 4 (v4.0 — versión final en BoriTech_v4.0.py): lleva el programa a programación orientada a objetos (Equipo y RegistroInventario), añade validación de entradas y manejo de excepciones (try / except).
