# Tasa de IVU en Puerto Rico
IMPUESTO_IVU = 0.115


class Equipo:
    # Guarda los datos de un equipo y valida que no vengan vacíos o en cero/negativos
    def __init__(self, nombre, precio, cantidad):
        nombre = nombre.strip()
        if not nombre:
            raise ValueError("El nombre del equipo no puede estar vacío.")
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a cero.")
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero.")

        self.nombre = nombre
        self.precio = float(precio)
        self.cantidad = int(cantidad)

    # Calcula el subtotal antes de descuentos e impuestos
    def calcular_subtotal(self):
        return self.precio * self.cantidad

    # Aplica un 5% de descuento si el subtotal pasa de $500
    def calcular_descuento(self):
        subtotal = self.calcular_subtotal()
        if subtotal > 500:
            return subtotal * 0.05
        return 0.0

    # Calcula el IVU sobre el monto ya descontado
    def calcular_ivu(self):
        base = self.calcular_subtotal() - self.calcular_descuento()
        return base * IMPUESTO_IVU

    # Calcula el total final con descuento e IVU
    def calcular_total(self):
        base = self.calcular_subtotal() - self.calcular_descuento()
        return base + self.calcular_ivu()

    # Muestra el desglose del equipo en pantalla
    def mostrar_resumen(self):
        subtotal = self.calcular_subtotal()
        descuento = self.calcular_descuento()
        ivu = self.calcular_ivu()
        total = self.calcular_total()

        print("\n" + "=" * 40)
        print("  RESUMEN DE REGISTRO DE INVENTARIO  ")
        print("=" * 40)
        print(f"Equipo registrado:       {self.nombre}")
        print(f"Cantidad de unidades:    {self.cantidad}")
        print(f"Precio por unidad:       ${self.precio:.2f}")
        if descuento > 0:
            print("¡Se aplicó un 5% de descuento por compra mayor a $500!")
        print(f"Subtotal inicial:        ${subtotal:.2f}")
        print(f"Descuento aplicado:      ${descuento:.2f}")
        print(f"Impuesto estimado (IVU): ${ivu:.2f}")
        print(f"Costo total abonado:     ${total:.2f}")
        print("=" * 40)


class RegistroInventario:
    # Mantiene la lista de equipos registrados durante la ejecución
    def __init__(self):
        self.equipos = []

    # Agrega un objeto Equipo a la lista
    def agregar(self, equipo):
        self.equipos.append(equipo)

    # Suma el total de todos los equipos registrados
    def total_general(self):
        return sum(eq.calcular_total() for eq in self.equipos)


# Pide los datos por teclado y maneja errores si escriben algo inválido
def solicitar_equipo():
    try:
        nombre = input("Ingrese el nombre del equipo electrónico: ")
        precio = float(input("Ingrese el precio del equipo electrónico ($): "))
        cantidad = int(input("Ingrese la cantidad de unidades recibidas: "))
        return Equipo(nombre, precio, cantidad)
    except ValueError as error:
        print(f"\n[ERROR] Dato inválido: {error}")
        return None


# Controla el ciclo de registro y muestra el resumen final
def procesar_registro():
    registro = RegistroInventario()
    continuar = "s"

    while continuar.lower() == "s":
        print("\n--- REGISTRO DE NUEVO EQUIPO ---")
        equipo = solicitar_equipo()

        if equipo is not None:
            registro.agregar(equipo)
            equipo.mostrar_resumen()

        continuar = input("\n¿Desea ingresar otro equipo? (s/n): ").strip()

    if registro.equipos:
        print(f"\nTotal acumulado de equipos registrados: {len(registro.equipos)}")
        print(f"Total general abonado (con IVU): ${registro.total_general():.2f}")

    print("\nPrograma finalizado. ¡Gracias por usar el sistema!")


# Punto de entrada del programa
if __name__ == "__main__":
    procesar_registro()